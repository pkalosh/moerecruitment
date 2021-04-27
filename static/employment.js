$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-employment .modal-content").html("");
        $("#modal-employment").modal("show");
      },
      success: function (data) {
        $("#modal-employment .modal-content").html(data.html_form);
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
          $("#employment-table tbody").html(data.html_book_list);
          $("#modal-employment").modal("hide");
        }
        else {
          $("#modal-employment .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-employment").click(loadForm);
  $("#modal-employment").on("submit", ".js-employment-create-form", saveForm);

  // Update book
  $("#employment-table").on("click", ".js-update-employment", loadForm);
  $("#modal-employment").on("submit", ".js-employment-update-form", saveForm);

  // Delete book
  $("#employment-table").on("click", ".js-delete-employment", loadForm);
  $("#modal-employment").on("submit", ".js-employment-delete-form", saveForm);

});
