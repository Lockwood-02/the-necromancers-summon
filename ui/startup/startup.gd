extends CenterContainer


func _ready() -> void:
	print("Startup scene ready.")


func _on_quit_pressed() -> void:
	get_tree().quit()
