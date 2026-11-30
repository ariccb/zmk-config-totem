/*
 * Held Backspace for the right outer pinky (tap ', hold Backspace).
 *
 * The hold-tap presses this once its 200 ms term runs out. Press deletes
 * once. Repeats start BSPC_HOLD_REP_START_MS later, so 750 ms after the
 * key went down, then come every BSPC_HOLD_REP_MS (30 ms, the Mac's fastest
 * key repeat). The key is tapped, not held, so the host's own repeat does
 * not run as well. Release, or a press of any other key, stops it, as the
 * host's repeat would. Matches the Leeloo's hold_tap.c.
 */

#define DT_DRV_COMPAT zmk_behavior_bspc_hold

#include <zephyr/device.h>
#include <zephyr/kernel.h>

#include <drivers/behavior.h>

#include <zmk/behavior.h>
#include <zmk/event_manager.h>
#include <zmk/events/keycode_state_changed.h>
#include <zmk/events/position_state_changed.h>

#include <dt-bindings/zmk/keys.h>

#define BSPC_HOLD_REP_START_MS 550
#define BSPC_HOLD_REP_MS 30

static struct k_work_delayable bspc_hold_work;
static bool held;

static void tap_bspc(void) {
    int64_t ts = k_uptime_get();

    raise_zmk_keycode_state_changed_from_encoded(BSPC, true, ts);
    raise_zmk_keycode_state_changed_from_encoded(BSPC, false, ts);
}

static void bspc_hold_work_handler(struct k_work *work) {
    ARG_UNUSED(work);

    if (!held) {
        return;
    }
    tap_bspc();
    k_work_schedule(&bspc_hold_work, K_MSEC(BSPC_HOLD_REP_MS));
}

static void stop(void) {
    held = false;
    k_work_cancel_delayable(&bspc_hold_work);
}

static int on_bspc_hold_pressed(struct zmk_behavior_binding *binding,
                                struct zmk_behavior_binding_event event) {
    ARG_UNUSED(binding);
    ARG_UNUSED(event);

    held = true;
    tap_bspc();
    k_work_schedule(&bspc_hold_work, K_MSEC(BSPC_HOLD_REP_START_MS));
    return ZMK_BEHAVIOR_OPAQUE;
}

static int on_bspc_hold_released(struct zmk_behavior_binding *binding,
                                 struct zmk_behavior_binding_event event) {
    ARG_UNUSED(binding);
    ARG_UNUSED(event);

    stop();
    return ZMK_BEHAVIOR_OPAQUE;
}

/* Another key going down ends the repeat. */
static int bspc_hold_listener(const zmk_event_t *eh) {
    const struct zmk_position_state_changed *ev = as_zmk_position_state_changed(eh);

    if (ev != NULL && ev->state && held) {
        stop();
    }
    return ZMK_EV_EVENT_BUBBLE;
}

ZMK_LISTENER(behavior_bspc_hold, bspc_hold_listener);
ZMK_SUBSCRIPTION(behavior_bspc_hold, zmk_position_state_changed);

static const struct behavior_driver_api behavior_bspc_hold_driver_api = {
    .binding_pressed = on_bspc_hold_pressed,
    .binding_released = on_bspc_hold_released,
#if IS_ENABLED(CONFIG_ZMK_BEHAVIOR_METADATA)
    .get_parameter_metadata = zmk_behavior_get_empty_param_metadata,
#endif
};

static int bspc_hold_init(const struct device *dev) {
    ARG_UNUSED(dev);
    k_work_init_delayable(&bspc_hold_work, bspc_hold_work_handler);
    return 0;
}

#define BSPC_HOLD_INST(n)                                                                          \
    BEHAVIOR_DT_INST_DEFINE(n, bspc_hold_init, NULL, NULL, NULL, POST_KERNEL,                      \
                            CONFIG_KERNEL_INIT_PRIORITY_DEFAULT, &behavior_bspc_hold_driver_api);

DT_INST_FOREACH_STATUS_OKAY(BSPC_HOLD_INST)
