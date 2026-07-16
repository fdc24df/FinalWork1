// მცირე ინტერაქტიულობა: ოთახის არჩევა, სავარაუდო ჯამის გამოთვლა და
// დაჯავშნის სტატუსის დემო-ჩვენება. რეალური ვალიდაცია/გადახდა/ლოგირება
// keeps living on the backend (hotel_booking_agency.py).

document.addEventListener("DOMContentLoaded", () => {
  const roomCards = document.querySelectorAll(".room-card");
  const selectedRoomInput = document.getElementById("selected-room");
  const nightsInput = document.getElementById("nights");
  const estimateValue = document.getElementById("estimate-value");
  const bookingForm = document.getElementById("booking-form");
  const budgetInput = document.getElementById("customer-budget");
  const statusMessage = document.getElementById("status-message");

  let selectedRoom = null;

  function updateEstimate() {
    if (!selectedRoom) {
      estimateValue.textContent = "—";
      return;
    }
    const nights = parseInt(nightsInput.value, 10) || 0;
    const total = selectedRoom.price * nights;
    estimateValue.textContent = `${total.toFixed(2)} ლარი`;
  }

  roomCards.forEach((card) => {
    const button = card.querySelector(".select-room");
    button.addEventListener("click", () => {
      if (card.classList.contains("booked")) return;

      roomCards.forEach((c) => c.classList.remove("selected"));
      card.classList.add("selected");

      selectedRoom = {
        number: card.dataset.room,
        price: parseFloat(card.dataset.price),
        type: card.dataset.type,
      };

      selectedRoomInput.value = `#${selectedRoom.number} — ${selectedRoom.type} (${selectedRoom.price} ლარი/ღამე)`;
      updateEstimate();
      document.getElementById("booking").scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });

  nightsInput.addEventListener("input", updateEstimate);

  bookingForm.addEventListener("submit", (event) => {
    event.preventDefault();

    if (!selectedRoom) {
      showStatus("ჯერ აირჩიეთ ოთახი ზემოთ მოცემული სიიდან.", "error");
      return;
    }

    const budget = parseFloat(budgetInput.value) || 0;
    const nights = parseInt(nightsInput.value, 10) || 0;
    const total = selectedRoom.price * nights;

    if (total > budget) {
      showStatus(
        `ბიუჯეტი არასაკმარისია: სჭირდებათ ${total.toFixed(2)} ლარი, ხელმისაწვდომია ${budget.toFixed(2)} ლარი.`,
        "error"
      );
      return;
    }

    const card = document.querySelector(`.room-card[data-room="${selectedRoom.number}"]`);
    card.classList.add("booked");
    card.classList.remove("selected");
    const badge = card.querySelector(".status-badge");
    badge.textContent = "დაკავებულია";
    badge.classList.remove("available");
    badge.classList.add("booked");
    card.querySelector(".select-room").disabled = true;

    showStatus(
      `დაჯავშნა დადასტურდა! ოთახი #${selectedRoom.number}, ${nights} ღამე, ჯამი ${total.toFixed(2)} ლარი.`,
      "success"
    );

    selectedRoom = null;
    selectedRoomInput.value = "";
    estimateValue.textContent = "—";
    bookingForm.reset();
    nightsInput.value = 1;
  });

  function showStatus(text, kind) {
    statusMessage.textContent = text;
    statusMessage.classList.remove("success", "error");
    statusMessage.classList.add(kind);
    statusMessage.scrollIntoView({ behavior: "smooth", block: "center" });
  }
});
