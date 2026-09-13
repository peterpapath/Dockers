import React from "react";
import ReactDOM from "react-dom";
import Sidebar from "./components/Sidebar";

// setting up mapbox
mapboxgl.accessToken =
  "YOUR_MAPBOX_TOKEN";

var map = new mapboxgl.Map({
  container: "map",
  style: "mapbox://styles/prakhar/cij2cpsn1004p8ykqqir34jm8",
  center: [-122.44, 37.77],
  zoom: 12,
});

ReactDOM.render(<Sidebar map={map} />, document.getElementById("sidebar"));

function formatHTMLforMarker(props) {
  var { name, hours, address } = props;
  var html =
    '<div class="marker-title">' +
    name +
    "</div>" +
    "<h4>Operating Hours</h4>" +
    "<span>" +
    hours +
    "</span>" +
    "<h4>Address</h4>" +
    "<span>" +
    address +
    "</span>";
  return html;
}

// setup popup display on the marker
map.on("click", function (e) {
  var features = map.queryRenderedFeatures(
    e.point, 
    { layers: ['trucks', 'trucks-highlight'], radius: 10, includeGeometry: true }
  );

  if (!features.length) return;

  var feature = features[0];

  new mapboxgl.Popup()
    .setLngLat(feature.geometry.coordinates)
    .setHTML(formatHTMLforMarker(feature.properties))
    .addTo(map);
});
