(function () {
    "use strict";

    const images = Array.from(document.getElementsByTagName("img"));

    function stopParentAnimation(image) {
        const parent = image.parentElement;
        if (parent) {
            parent.style.animation = "none";
        }
    }

    images.forEach((image) => {
        if (image.complete) {
            stopParentAnimation(image);
        } else {
            image.addEventListener("load", () => {
                stopParentAnimation(image);
            });
        }
    });
})();
