// In-Phong: dong ho cac thu do + ngay hom nay (gio may nguoi doc, khong goi mang).
(function () {
  var THU = ["Chủ nhật", "Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy"];
  function chay() {
    var bay = new Date();
    document.querySelectorAll(".dh").forEach(function (el) {
      try {
        el.querySelector("b").textContent = new Intl.DateTimeFormat("vi-VN", {
          timeZone: el.getAttribute("data-tz"), hour: "2-digit", minute: "2-digit", hour12: false
        }).format(bay);
      } catch (e) {}
    });
    var hn = new Date(bay.toLocaleString("en-US", { timeZone: "Asia/Ho_Chi_Minh" }));
    var n = document.getElementById("hom-nay");
    if (n) n.textContent = THU[hn.getDay()] + " " + String(hn.getDate()).padStart(2, "0") + "/" +
      String(hn.getMonth() + 1).padStart(2, "0") + "/" + hn.getFullYear();
  }
  chay();
  setInterval(chay, 20000);
})();
