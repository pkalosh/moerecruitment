$(function () {

  /* Functions */

  var loadForm = function () {
    var btn = $(this);
    $.ajax({
      url: btn.attr("data-url"),
      type: 'get',
      dataType: 'json',
      beforeSend: function () {
        $("#modal-academic .modal-content").html("");
        $("#modal-academic").modal("show");
      },
      success: function (data) {
        $("#modal-academic .modal-content").html(data.html_form);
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
          $("#academic-table tbody").html(data.html_book_list);
          $("#modal-academic").modal("hide");
        }
        else {
          $("#modal-academic .modal-content").html(data.html_form);
        }
      }
    });
    return false;
  };


  /* Binding */

  // Create book
  $(".js-create-academic").click(loadForm);
  $("#modal-academic").on("submit", ".js-academic-create-form", saveForm);

  // Update book
  $("#academic-table").on("click", ".js-update-academic", loadForm);
  $("#modal-academic").on("submit", ".js-academic-update-form", saveForm);

  // Delete book
  $("#academic-table").on("click", ".js-delete-academic", loadForm);
  $("#modal-academic").on("submit", ".js-academic-delete-form", saveForm);

});