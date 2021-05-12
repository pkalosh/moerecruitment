$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-membership .modal-content").html("");
        $("#modal-membership").modal("show");
      },
      success: function (data) {
        $("#modal-membership .modal-content").html(data.html_form);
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
          $("#membership-table tbody").html(data.html_book_list);
          $("#modal-membership").modal("hide");
        }
        else {
          $("#modal-membership .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-membership").click(loadForm);
  $("#modal-membership").on("submit", ".js-membership-create-form", saveForm);

  // Update book
  $("#membership-table").on("click", ".js-update-membership", loadForm);
  $("#modal-membership").on("submit", ".js-membership-update-form", saveForm);

  // Delete book
  $("#membership-table").on("click", ".js-delete-membership", loadForm);
  $("#modal-membership").on("submit", ".js-membership-delete-form", saveForm);

});
