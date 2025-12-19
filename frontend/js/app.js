let selectedSlot = null;

const slotsDiv = document.getElementById("slots");
const message = document.getElementById("message");

// When date changes → fetch slots from backend
document.getElementById("datePicker").addEventListener("change", async () => {
    const date = document.getElementById("datePicker").value;

    slotsDiv.innerHTML = "";
    message.innerText = "";
    selectedSlot = null;

    if (!date) return;

    try {
        const res = await fetch(
            `http://127.0.0.1:8000/available-slots?date=${date}`
        );
        const data = await res.json();

        if (data.slots.length === 0) {
            slotsDiv.innerText = "No slots available";
            return;
        }

        data.slots.forEach(slot => {
            const div = document.createElement("div");
            div.className = "slot";
            div.innerText = slot;

            div.onclick = () => {
                document
                    .querySelectorAll(".slot")
                    .forEach(s => s.classList.remove("selected"));

                div.classList.add("selected");
                selectedSlot = slot;
            };

            slotsDiv.appendChild(div);
        });

    } catch (err) {
        console.error(err);
        message.innerText = "Error loading slots";
    }
});

// Book appointment
async function bookSlot() {
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const date = document.getElementById("datePicker").value;

    if (!name || !email || !date || !selectedSlot) {
        message.innerText = "Please fill all fields and select a slot";
        return;
    }

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/book",
            {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    name,
                    email,
                    date,
                    slot: selectedSlot
                })
            }
        );

        const result = await response.json();
        message.innerText = result.message;

    } catch (err) {
        console.error(err);
        message.innerText = "Booking failed";
    }
}
