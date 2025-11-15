from flask import Flask, request, redirect
import datetime
import random

app = Flask(__name__)

WIZ_TAUNTS = [
    "flag{nice_try_but_wrong_repo}",
    "🧙‍♂️ The Wiz sent you here? LOL",
    "ERROR: S3 bucket not found (because this isn't AWS dummy)",
    "Looking for exposed secrets? Try harder",
    "CONGRATULATIONS! You found... absolutely nothing",
    "Cloud misconfiguration detected: YOUR BRAIN",
    "Access Denied. Reason: skill issue",
    "This repo has better security than your CTF attempts"
]

@app.route('/')
def track():
    ip = request.remote_addr
    ua = request.headers.get('User-Agent', 'unknown')
    
    taunt = random.choice(WIZ_TAUNTS)
    
    # check if they're using scanning tools
    scanner_detected = any(tool in ua.lower() for tool in ['curl', 'wget', 'python', 'postman', 'burp'])
    
    if scanner_detected:
        print(f"🎯 SCANNER DETECTED from {ip}: {ua}")
        print(f"   Message: {taunt}")
    else:
        print(f"👀 Regular click from {ip}")
        print(f"   {taunt}")
    
    # log everything
    log_entry = f"{datetime.datetime.now()} | {ip} | {ua} | Scanner: {scanner_detected}\n"
    with open('wiz_victims.log', 'a') as f:
        f.write(log_entry)
    
    return redirect('https://github.com/mrodrgzdv92')

@app.route('/flag')
def fake_flag():
    """easter egg for the curious"""
    return "flag{you_thought_lmao_🤡}"

@app.route('/stats')
def stats():
    try:
        with open('wiz_victims.log', 'r') as f:
            lines = f.readlines()
        
        scanners = sum(1 for line in lines if "Scanner: True" in line)
        
        return f"""
        <h1>🧙‍♂️ Wiz Challenge Honeypot Stats</h1>
        <p>Total attempts: {len(lines)}</p>
        <p>Script kiddies detected: {scanners}</p>
        <p>Success rate: 0%</p>
        <hr>
        <h3>Recent victims:</h3>
        <pre>{''.join(lines[-15:])}</pre>
        """
    except:
        return "No one fell for it yet 😢"

if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════╗
    ║  Wiz Challenge Honeypot Active     ║
    ║  Catching hackers since 5 min ago  ║
    ╚════════════════════════════════════╝
    """)
    app.run(h
