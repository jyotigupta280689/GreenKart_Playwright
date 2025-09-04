#!/bin/bash

# Run tests with different browsers in parallel
pytest -n 1 --browser chromium --headed --slowmo 5000 &
CHROMIUM_PID=$!

pytest -n 1 --browser firefox --headed --slowmo 5000 &
FIREFOX_PID=$!

# Wait for both to complete
wait $CHROMIUM_PID
wait $FIREFOX_PID

echo "All browser tests completed"