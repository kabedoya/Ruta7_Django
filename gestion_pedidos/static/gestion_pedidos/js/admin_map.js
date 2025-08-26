
document.addEventListener('DOMContentLoaded', function () {
    // Find the latitude and longitude fields
    var latField = document.getElementById('id_latitud');
    var lonField = document.getElementById('id_longitud');

    if (latField && lonField) {
        // Create a container for the map and add it after the longitude field
        var mapDiv = document.createElement('div');
        mapDiv.id = 'admin-map';
        mapDiv.style.height = '400px';
        mapDiv.style.width = '100%';
        mapDiv.style.marginBottom = '20px';
        
        var fieldset = latField.closest('.form-row');
        if (!fieldset) {
            fieldset = latField.closest('fieldset');
        }
        
        if(fieldset){
            fieldset.after(mapDiv);
        }


        // Initialize the map
        var map = L.map('admin-map').setView([4.4389, -75.2322], 13); // Default to Ibagué
        var marker;

        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        }).addTo(map);

        // Function to update marker and input fields
        function updateMarker(lat, lon) {
            latField.value = lat.toFixed(6);
            lonField.value = lon.toFixed(6);

            var latlng = [lat, lon];
            if (marker) {
                marker.setLatLng(latlng);
            } else {
                marker = L.marker(latlng).addTo(map);
            }
            map.setView(latlng);
        }

        // Add a click event to the map
        map.on('click', function(e) {
            updateMarker(e.latlng.lat, e.latlng.lng);
        });

        // Check for existing values on page load (for editing existing entries)
        if (latField.value && lonField.value) {
            var initialLat = parseFloat(latField.value);
            var initialLon = parseFloat(lonField.value);
            if (!isNaN(initialLat) && !isNaN(initialLon)) {
                updateMarker(initialLat, initialLon);
                map.setView([initialLat, initialLon], 13);
            }
        } else {
            // Try to get user's current location if no values are set
            if (navigator.geolocation) {
                navigator.geolocation.getCurrentPosition(function(position) {
                    updateMarker(position.coords.latitude, position.coords.longitude);
                    map.setView([position.coords.latitude, position.coords.longitude], 13);
                }, function(error) {
                    console.error("Error getting geolocation: ", error);
                });
            }
        }
    }
});
