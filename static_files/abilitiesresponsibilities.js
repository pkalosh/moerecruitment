$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-responsibilities .modal-content").html("");
        $("#modal-responsibilities").modal("show");
      },
      success: function (data) {
        $("#modal-responsibilities .modal-content").html(data.html_form);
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
          $("#responsibilities-table tbody").html(data.html_book_list);
          $("#modal-responsibilities").modal("hide");
        }
        else {
          $("#modal-responsibilities .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-responsibilities").click(loadForm);
  $("#modal-responsibilities").on("submit", ".js-responsibilities-create-form", saveForm);

  // Update book
  $("#responsibilities-table").on("click", ".js-update-responsibilities", loadForm);
  $("#modal-responsibilities").on("submit", ".js-responsibilities-update-form", saveForm);

  // Delete book
  $("#responsibilities-table").on("click", ".js-delete-responsibilities", loadForm);
  $("#modal-responsibilities").on("submit", ".js-responsibilities-delete-form", saveForm);

});
