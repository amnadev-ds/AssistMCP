from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Amna's MCP Server")

@mcp.tool()
def greet(name: str) -> str:
    """Greets a person by name"""
    return f"Assalam o Alaikum, {name}! MCP is working!"

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Adds two numbers"""
    return a + b

@mcp.tool()
def read_file(filepath: str) -> str:
    """Reads and returns the content of a file"""
    with open(filepath, 'r') as f:
        return f.read()
import json
import os
import datetime
import urllib.request

CITY_COORDS = {
    "lahore":    (31.5497, 74.3436),
    "karachi":   (24.8607, 67.0011),
    "islamabad": (33.6844, 73.0479),
    "london":    (51.5074, -0.1278),
    "dubai":     (25.2048, 55.2708),
}

GRADE_POINTS = {
    "A+": 4.0, "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D+": 1.3, "D": 1.0, "F":  0.0,
}

@mcp.tool()
def save_note(title: str, content: str) -> str:
    """Saves a note to a local file with timestamp"""
    os.makedirs("notes", exist_ok=True)
    safe_title = title.strip().replace(" ", "_")
    filename = f"notes/{safe_title}.txt"
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Title   : {title}\nSaved at: {timestamp}\n{'-'*40}\n\n{content}")
    return f"✅ Note saved! File: {filename} | Time: {timestamp}"

def decode_weather_code(code: int) -> str:
    codes = {0:"Clear sky ☀️",1:"Mainly clear 🌤",2:"Partly cloudy ⛅",
             3:"Overcast ☁️",51:"Light drizzle 🌦",61:"Slight rain 🌧",
             63:"Moderate rain 🌧",71:"Slight snow 🌨",80:"Showers 🌦",95:"Thunderstorm ⛈"}
    return codes.get(code, f"Code {code}")

@mcp.tool()
def get_weather(city: str) -> str:
    """Returns current temperature and weather for a city"""
    city_lower = city.lower().strip()
    if city_lower not in CITY_COORDS:
        return f"❌ City not found. Available: {', '.join(CITY_COORDS.keys())}"
    lat, lon = CITY_COORDS[city_lower]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        with urllib.request.urlopen(url, timeout=5) as r:
            data = json.loads(r.read().decode())
        w = data["current_weather"]
        return f"🌤 {city.title()}: {w['temperature']}°C, {decode_weather_code(w['weathercode'])}, Wind: {w['windspeed']} km/h"
    except Exception as e:
        return f"❌ Error: {str(e)}"

@mcp.tool()
def calculate_cgpa(courses_json: str) -> str:
    """Calculates CGPA from JSON list of courses with grade and credits"""
    try:
        courses = json.loads(courses_json)
    except:
        return "❌ Invalid JSON format"
    total_pts, total_cr, lines = 0.0, 0, []
    for c in courses:
        grade = c.get("grade","").upper().strip()
        credits = int(c.get("credits", 3))
        if grade not in GRADE_POINTS:
            return f"❌ Unknown grade: {grade}"
        gp = GRADE_POINTS[grade]
        total_pts += gp * credits
        total_cr  += credits
        lines.append(f"  {c.get('name','?'):<20} {grade:<4} {credits}cr → {gp*credits:.2f}pts")
    cgpa = total_pts / total_cr
    result = "📊 CGPA Breakdown:\n" + "\n".join(lines)
    result += f"\n{'─'*40}\n✅ CGPA: {cgpa:.2f} / 4.00"
    if cgpa >= 3.7: result += "  🏆 Dean's List!"
    elif cgpa >= 3.0: result += "  💪 Keep pushing!"
    return result
if __name__ == "__main__":
    mcp.run(transport="stdio")