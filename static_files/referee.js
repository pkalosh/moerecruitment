$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-referee .modal-content").html("");
        $("#modal-referee").modal("show");
      },
      success: function (data) {
        $("#modal-referee .modal-content").html(data.html_form);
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
          $("#referee-table tbody").html(data.html_book_list);
          $("#modal-referee").modal("hide");
        }
        else {
          $("#modal-referee .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-referee").click(loadForm);
  $("#modal-referee").on("submit", ".js-referee-create-form", saveForm);

  // Update book
  $("#referee-table").on("click", ".js-update-referee", loadForm);
  $("#modal-referee").on("submit", ".js-referee-update-form", saveForm);

  // Delete book
  $("#referee-table").on("click", ".js-delete-referee", loadForm);
  $("#modal-referee").on("submit", ".js-referee-delete-form", saveForm);

});
