function reserveTable() {

    let name = document.getElementById("name").value;
    let date = document.getElementById("date").value;
    let guests = document.getElementById("guests").value;

    document.getElementById("message").innerHTML =
        `Reservation Successful!<br>
         Name: ${name}<br>
         Date: ${date}<br>
         Guests: ${guests}`;
}