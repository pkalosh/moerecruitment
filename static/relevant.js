$(function () {

    /* Functions */
  
    var loadForm = function () {
      var btn = $(this);
      $.ajax({
        url: btn.attr("data-url"),
        type: 'get',
        dataType: 'json',
        beforeSend: function () {
          $("#modal-relevant .modal-content").html("");
          $("#modal-relevant").modal("show");
        },
        success: function (data) {
          $("#modal-relevant .modal-content").html(data.html_form);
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
            $("#relevant-table tbody").html(data.html_book_list);
            $("#modal-relevant").modal("hide");
          }
          else {
            $("#modal-relevant .modal-content").html(data.html_form);
          }
        }
      });
      return false;
    };
  
  
    /* Binding */
  
    // Create book
    $(".js-create-relevant").click(loadForm);
    $("#modal-relevant").on("submit", ".js-relevant-create-form", saveForm);
  
    // Update book
    $("#relevant-table").on("click", ".js-update-relevant", loadForm);
    $("#modal-relevant").on("submit", ".js-relevant-update-form", saveForm);
  
    // Delete book
    $("#relevant-table").on("click", ".js-delete-relevant", loadForm);
    $("#modal-relevant").on("submit", ".js-relevant-delete-form", saveForm);
  
  });
  