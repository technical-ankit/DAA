var map = L.map('map').setView([28.6139, 77.2090], 12);

L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {}).addTo(map);

let polyline;
let marker;

function getRoute() {
let start = document.getElementById("start").value;
let end = document.getElementById("end").value;

fetch(`/get_route?start=${start}&end=${end}`)
.then(res => res.json())
.then(data => {

if (polyline) map.removeLayer(polyline);
if (marker) map.removeLayer(marker);

polyline = L.polyline(data.route, {color: 'blue', weight: 5}).addTo(map);
map.fitBounds(polyline.getBounds());

marker = L.marker(data.route[0]).addTo(map);

let i = 0;
function animate() {
if (i < data.route.length) {
marker.setLatLng(data.route[i]);
i++;
setTimeout(animate, 30);
}
}
animate();

document.getElementById("info").innerText =
"Distance: " + (data.distance/1000).toFixed(2) + " km | Time: " +
(data.duration/60).toFixed(2) + " mins";
});
}
