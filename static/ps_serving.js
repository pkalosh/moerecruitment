$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-ps_serving .modal-content").html("");
        $("#modal-ps_serving").modal("show");
      },
      success: function (data) {
        $("#modal-ps_serving .modal-content").html(data.html_form);
      }
    });
  };

  var saveForm = function () {
    var form = $(this);
    $.ajax({
      url: form.attr("action"),
      data: form.serialize(),
      type: form.attr("method"),
      dataType: 'json',
      success: function (data) {
        if (data.form_is_valid) {
          $("#ps_serving-table tbody").html(data.html_book_list);
          $("#modal-ps_serving").modal("hide");
        }
        else {
          $("#modal-ps_serving .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-ps_serving").click(loadForm);
  $("#modal-ps_serving").on("submit", ".js-ps_serving-create-form", saveForm);

  // Update book
  $("#ps_serving-table").on("click", ".js-update-ps_serving", loadForm);
  $("#modal-ps_serving").on("submit", ".js-ps_serving-update-form", saveForm);

  // Delete book
  $("#ps_serving-table").on("click", ".js-delete-ps_serving", loadForm);
  $("#ps_serving-academic").on("submit", ".js-ps_serving-delete-form", saveForm);

});