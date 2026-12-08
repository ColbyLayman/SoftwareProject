<?php

if (function_exists('xdebug_start_code_coverage')) {

    xdebug_start_code_coverage(
        XDEBUG_CC_UNUSED | XDEBUG_CC_DEAD_CODE
    );

    register_shutdown_function(function () {

        $coverage = xdebug_get_code_coverage();

        $filename = '/tmp/opencart-coverage/'
            . uniqid('coverage_', true)
            . '.json';

        file_put_contents(
            $filename,
            json_encode($coverage)
        );

        xdebug_stop_code_coverage();
    });
}