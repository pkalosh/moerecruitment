<<<<<<< HEAD
/*global django:true, jQuery:false*/
=======
/*global jQuery:false*/
'use strict';
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
/* Puts the included jQuery into our own namespace using noConflict and passing
 * it 'true'. This ensures that the included jQuery doesn't pollute the global
 * namespace (i.e. this preserves pre-existing values for both window.$ and
 * window.jQuery).
 */
<<<<<<< HEAD
var django = django || {};
django.jQuery = jQuery.noConflict(true);
=======
window.django = {jQuery: jQuery.noConflict(true)};
>>>>>>> a9ebe480f45537042441546e64827d894eb9fa0a
