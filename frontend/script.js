
const API_URL = "http://127.0.0.1:8000";

async function loadMetrics() {
    try {
        const response = await fetch(`${API_URL}/metrics`);

        if (!response.ok) {
            throw new Error(`API returned ${response.status}`);
        }

        const data = await response.json();

        document.getElementById("totalExecutions").textContent =
            data.total_executions;

        document.getElementById("successfulExecutions").textContent =
            data.successful_executions;

        document.getElementById("failedVerifications").textContent =
            data.failed_verifications;

        document.getElementById("successRate").textContent =
            data.success_rate + "%";

        console.log("Metrics loaded:", data);

    } catch (error) {
        console.error("Metrics loading failed:", error);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    const runBtn = document.getElementById("runBtn");
    const taskInput = document.getElementById("task");
    const output = document.getElementById("output");

    loadMetrics();

    runBtn.addEventListener("click", async () => {
        const task = taskInput.value.trim();

        if (!task) {
            output.textContent = "Please enter a task first.";
            return;
        }

        runBtn.disabled = true;
        runBtn.textContent = "Running...";
        output.textContent = "Agent is executing...";

        try {
            const response = await fetch(`${API_URL}/run`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ task })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Execution failed");
            }

            output.textContent = JSON.stringify(data, null, 2);
            await loadMetrics();

        } catch (error) {
            output.textContent = "Error: " + error.message;

        } finally {
            runBtn.disabled = false;
            runBtn.textContent = "Run Agent →";
        }
    });

    setInterval(loadMetrics, 5000);
});
