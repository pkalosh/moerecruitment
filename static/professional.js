$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-professional .modal-content").html("");
        $("#modal-professional").modal("show");
      },
      success: function (data) {
        $("#modal-professional .modal-content").html(data.html_form);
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
          $("#professional-table tbody").html(data.html_book_list);
          $("#modal-professional").modal("hide");
        }
        else {
          $("#modal-professional .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-professional").click(loadForm);
  $("#modal-professional").on("submit", ".js-professional-create-form", saveForm);

  // Update book
  $("#professional-table").on("click", ".js-update-professional", loadForm);
  $("#modal-professional").on("submit", ".js-professional-update-form", saveForm);

  // Delete book
  $("#professional-table").on("click", ".js-delete-professional", loadForm);
  $("#modal-professional").on("submit", ".js-professional-delete-form", saveForm);

});
