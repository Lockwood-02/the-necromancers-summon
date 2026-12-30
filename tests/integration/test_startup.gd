extends GutTest

const STARTUP_SCENE: PackedScene = preload("res://ui/startup/startup.tscn")

var _startup: CenterContainer


func before_each() -> void:
	_startup = STARTUP_SCENE.instantiate() as CenterContainer
	add_child_autofree(_startup)


func test_main_scene_is_startup() -> void:
	assert_eq(ProjectSettings.get_setting("application/run/main_scene"), STARTUP_SCENE.resource_path)


func test_startup_quit_button() -> void:
	var button := _startup.get_node_or_null("Content/Quit") as Button
	assert_not_null(button)
	if button != null:
		assert_eq(button.text, "Quit")
		assert_true(button.pressed.is_connected(Callable(_startup, "_on_quit_pressed")))
