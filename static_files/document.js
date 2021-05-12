$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-document .modal-content").html("");
        $("#modal-document").modal("show");
      },
      success: function (data) {
        $("#modal-document .modal-content").html(data.html_form);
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
          $("#document-table tbody").html(data.html_book_list);
          $("#modal-document").modal("hide");
        }
        else {
          $("#modal-document .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-document").click(loadForm);
  $("#modal-document").on("submit", ".js-document-create-form", saveForm);

  // Update book
  $("#document-table").on("click", ".js-update-document", loadForm);
  $("#modal-document").on("submit", ".js-document-update-form", saveForm);

  // Delete book
  $("#document-table").on("click", ".js-delete-document", loadForm);
  $("#modal-document").on("submit", ".js-document-delete-form", saveForm);

});
