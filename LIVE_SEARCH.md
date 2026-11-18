# Real-time search

The sidebar search now queries all modules visible to the signed-in user after 2 characters, with a 220ms debounce. Results are scoped to the active organization, capped at 30 overall and 6 per module, and link directly to record details. Keyboard controls: Up/Down, Enter and Escape. The standard vehicle search remains the no-JavaScript fallback.
