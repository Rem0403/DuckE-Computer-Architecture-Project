
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from gpiozero import Motor
from pydantic import BaseModel
import os
from openai import OpenAI
import pyttsx3
import threading

class ChatRequest(BaseModel):
    message: str

app = FastAPI(title="DuckBot Backend")
client = OpenAI(api_key="OPENAI_KEY")  # Replace with your actual OpenAI API key



LEFT_FRONT=27
LEFT_BACK=17

RIGHT_FRONT=22
RIGHT_BACK=23

left_motor = Motor(forward=LEFT_FRONT,backward=LEFT_BACK)
right_motor = Motor(forward=RIGHT_FRONT,backward=RIGHT_BACK)

def stop_motors():
    left_motor.stop()
    right_motor.stop()
    
def move_forward():
    stop_motors()
    left_motor.forward()
    right_motor.forward()
    
def move_backward():
    stop_motors()
    left_motor.backward()
    right_motor.backward()
    
def turn_left():
    stop_motors()
    left_motor.backward()
    right_motor.forward()
    
def turn_right():
    stop_motors()
    left_motor.forward()
    right_motor.backward()

def write_response_to_file(response_text):
    """Write AI response to ai_responses.txt file"""
    try:
        with open('ai_responses.txt', 'w') as f:
            f.write(response_text)
    except Exception as e:
        print(f"Error writing to file: {e}")

def speak_response(response_text):
    """Use text-to-speech to read the response aloud"""
    try:
        engine = pyttsx3.init()
        engine.say(response_text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error speaking response: {e}")
    
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>DuckBot</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                margin: 0;
                padding: 0;
            }

            h1 {
                margin-top: 20px;
            }

            .tabs {
                display: flex;
                justify-content: center;
                gap: 10px;
                margin: 20px 0;
            }

            .tab-button {
                padding: 12px 20px;
                font-size: 18px;
                border: none;
                border-radius: 10px;
                background-color: #dddddd;
            }

            .tab-content {
                display: none;
                padding: 20px;
            }

            .tab-content.active {
                display: block;
            }

            #status {
                font-size: 20px;
                margin-bottom: 20px;
            }

            .controller {
                display: grid;
                grid-template-columns: 100px 100px 100px;
                grid-template-rows: 100px 100px 100px;
                gap: 15px;
                justify-content: center;
                align-items: center;
                margin-top: 20px;
                touch-action: manipulation;
            }

            .empty {
                width: 100px;
                height: 100px;
            }

            .control-btn {
                width: 100px;
                height: 100px;
                font-size: 36px;
                border: none;
                border-radius: 20px;
                background-color: #e6e6e6;
            }

            .stop {
                border-radius: 50%;
                font-size: 32px;
                font-weight: bold;
            }

            .chat-box {
                max-width: 500px;
                margin: 0 auto;
                text-align: left;
            }

            #chatInput {
                width: 70%;
                padding: 12px;
                font-size: 16px;
            }

            #sendBtn {
                padding: 12px 18px;
                font-size: 16px;
                border: none;
                border-radius: 8px;
                background-color: #dddddd;
            }

            #chatResponse {
                margin-top: 20px;
                padding: 15px;
                min-height: 80px;
                border: 1px solid #ccc;
                border-radius: 10px;
                background: #f8f8f8;
                white-space: pre-wrap;
            }
        </style>
    </head>
    <body>
        <h1>DuckBot</h1>

        <div class="tabs">
            <button class="tab-button" onclick="showTab('controllerTab')">Controller</button>
            <button class="tab-button" onclick="showTab('textBotTab')">Text Bot</button>
        </div>

        <div id="controllerTab" class="tab-content active">
            <p id="status">Status: Ready</p>

            <div class="controller">
                <div class="empty"></div>

                <button class="control-btn"
                    onmousedown="startCommand('forward')"
                    onmouseup="stopCommand()"
                    onmouseleave="stopCommand()"
                    ontouchstart="startCommand('forward'); return false;"
                    ontouchend="stopCommand(); return false;"
                    ontouchcancel="stopCommand(); return false;"
                >↑</button>

                <div class="empty"></div>

                <button class="control-btn"
                    onmousedown="startCommand('left')"
                    onmouseup="stopCommand()"
                    onmouseleave="stopCommand()"
                    ontouchstart="startCommand('left'); return false;"
                    ontouchend="stopCommand(); return false;"
                    ontouchcancel="stopCommand(); return false;"
                >←</button>

                <button class="control-btn stop" onclick="stopCommand()">○</button>

                <button class="control-btn"
                    onmousedown="startCommand('right')"
                    onmouseup="stopCommand()"
                    onmouseleave="stopCommand()"
                    ontouchstart="startCommand('right'); return false;"
                    ontouchend="stopCommand(); return false;"
                    ontouchcancel="stopCommand(); return false;"
                >→</button>

                <div class="empty"></div>

                <button class="control-btn"
                    onmousedown="startCommand('backward')"
                    onmouseup="stopCommand()"
                    onmouseleave="stopCommand()"
                    ontouchstart="startCommand('backward'); return false;"
                    ontouchend="stopCommand(); return false;"
                    ontouchcancel="stopCommand(); return false;"
                >↓</button>

                <div class="empty"></div>
            </div>
        </div>

        <div id="textBotTab" class="tab-content">
            <div class="chat-box">
                <h2>Text Bot</h2>
                <input id="chatInput" type="text" placeholder="Type a message..." />
                <button id="sendBtn" onclick="sendChat()">Send</button>
                <div id="chatResponse">Bot reply will appear here.</div>
            </div>
        </div>

        <script>
            let activeCommand = null;

            function showTab(tabId) {
                document.getElementById('controllerTab').classList.remove('active');
                document.getElementById('textBotTab').classList.remove('active');
                document.getElementById(tabId).classList.add('active');
            }

            async function sendCommand(command) {
                try {
                    const response = await fetch('/' + command, {
                        method: 'POST'
                    });
                    const data = await response.json();
                    document.getElementById('status').innerText = 'Status: ' + data.status;
                } catch (error) {
                    document.getElementById('status').innerText = 'Error sending ' + command;
                    console.error(error);
                }
            }

            function startCommand(command) {
                if (activeCommand === command) return;
                activeCommand = command;
                sendCommand(command);
            }

            function stopCommand() {
                activeCommand = null;
                sendCommand('stop');
            }

            async function sendChat() {
                const input = document.getElementById('chatInput');
                const responseBox = document.getElementById('chatResponse');
                const message = input.value.trim();

                if (!message) return;

                responseBox.innerText = 'Thinking...';

                try {
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({ message: message })
                    });

                    const data = await response.json();
                    responseBox.innerText = data.reply;
                } catch (error) {
                    responseBox.innerText = 'Error talking to bot.';
                    console.error(error);
                }
            }
        </script>
    </body>
    </html>
    """
    
@app.post("/forward")
def motor_forward():
    move_forward()
    return {"status": "forward"}
    
@app.post("/backward")
def motor_backward():
    move_backward()
    return {"status": "backward"}
    
@app.post("/left")
def motor_left():
    turn_left()
    return {"status": "left"}
    
@app.post("/right")
def motor_right():
    turn_right()
    return {"status": "right"}
    
@app.post("/stop")
def motor_stop():
    stop_motors()
    return {"status": "stop"}
    
@app.post("/chat")
def chat(req: ChatRequest):
    user_message = req.message

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=user_message
        )
        reply_text = response.output_text
        
        # Write response to file
        write_response_to_file(reply_text)
        
        # Speak response in background thread
        speak_thread = threading.Thread(target=speak_response, args=(reply_text,))
        speak_thread.daemon = True
        speak_thread.start()
        
        return {"reply": reply_text}
    except Exception as e:
        error_msg = f"Error: {str(e)}"
        write_response_to_file(error_msg)
        return {"reply": error_msg}

#pip install fastapi uvicorn gpiozero pyttsx3 openai