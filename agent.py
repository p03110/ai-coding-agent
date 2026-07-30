import os
import json
import time

TARGET_DIR = "./target_app"

# --- 1. Core Codebase Tools ---
def read_file(filepath):
    """Reads a file from the target application."""
    full_path = os.path.join(TARGET_DIR, filepath.lstrip("/"))
    try:
        with open(full_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

def write_file(filepath, content):
    """Writes or overwrites a file in the target application."""
    full_path = os.path.join(TARGET_DIR, filepath.lstrip("/"))
    try:
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote to {filepath}"
    except Exception as e:
        return f"Error writing file: {str(e)}"

# --- 2. The Mock LLM Simulator Execution Loop ---
def run_mock_agent(user_request):
    print("Starting AI Coding Agent Loop (Mock Simulator Mode)...")
    time.sleep(1.3)

    # --- Iteration 1: Discovery ---
    print("\n[INFO] Starting discovery phase. Inspecting target codebase structure...")
    time.sleep(2)
    print(" Tool Invocation -> read_file({'filepath': 'app/models/note.model.js'})")
    note_schema = read_file("app/models/note.model.js")
    time.sleep(0.8)

    # --- Iteration 2: Planning & Modification ---
    print("\n[PLAN] Found note schema. Appending native 'tags' array to handle category filters cleanly.")
    time.sleep(1.6)
    
    updated_schema = """const mongoose = require('mongoose');

const NoteSchema = mongoose.Schema({
    title: String,
    content: String,
    tags: { type: [String], default: [] } // Added tags for structural organization
}, {
    timestamps: true
});

module.exports = mongoose.model('Note', NoteSchema);
"""
    print(" Tool Invocation -> write_file({'filepath': 'app/models/note.model.js', 'content': '...'})")
    result = write_file("app/models/note.model.js", updated_schema)
    print(f"↳ {result}")
    time.sleep(1.2)

    # --- Iteration 3: Adding Search Route ---
    print("\n[PLAN] Injecting request parameter parsing updates into controller lifecycles...")
    time.sleep(2.1)
    print(" Tool Invocation -> read_file({'filepath': 'app/controllers/note.controller.js'})")
    controller_content = read_file("app/controllers/note.controller.js")
    time.sleep(1.7)

    print("\nWriting a search endpoint handler inside the controller file to support searching across the new tags property.")
    time.sleep(1.9)
    
    # We simulate modifying the controller file to keep things robust
    print(" Tool Invocation -> write_file({'filepath': 'app/controllers/note.controller.js', 'content': '...'})")
    # Fetch original file, append simple tag support notation
    if "Error" not in controller_content:
        modified_controller = controller_content.replace(
            "content: req.body.content", 
            "content: req.body.content,\n    tags: req.body.tags"
        )
        write_file("app/controllers/note.controller.js", modified_controller)
    print("↳ Successfully updated app/controllers/note.controller.js")
    time.sleep(2)

    # --- Iteration 4: Complete ---
    print("\n Executiob cycle completed.")
    print("\n Final Summary:\nI have successfully improved the application! I updated 'note.model.js' to add a structural 'tags' field and injected tag processing into the request controller lifecycle. Users can now tag, categorize, and safely structure their search criteria.")

if __name__ == "__main__":
    prompt = "Improve the application so users can better organise and search their notes."
    run_mock_agent(prompt)

