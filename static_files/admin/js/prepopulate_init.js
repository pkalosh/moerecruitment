<<<<<<< HEAD
(function($) {
    'use strict';
    var fields = $('#django-admin-prepopulated-fields-constants').data('prepopulatedFields');
=======
'use strict';
{
    const $ = django.jQuery;
    const fields = $('#django-admin-prepopulated-fields-constants').data('prepopulatedFields');
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
    $.each(fields, function(index, field) {
        $('.empty-form .form-row .field-' + field.name + ', .empty-form.form-row .field-' + field.name).addClass('prepopulated_field');
        $(field.id).data('dependency_list', field.dependency_list).prepopulate(
            field.dependency_ids, field.maxLength, field.allowUnicode
        );
    });
<<<<<<< HEAD
})(django.jQuery);
=======
}
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
