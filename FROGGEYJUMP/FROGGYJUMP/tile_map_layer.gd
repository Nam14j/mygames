extends TileMapLayer

@onready var label: Label = $"../CanvasLayer/Label"
@onready var marker: Marker2D = $"../Marker2D"
func show_win_screen() -> void:
		label.visible = true
		
func _ready() -> void:
		label.visible = false

func check_tile_hit(hit_position: Vector2, hit_normal: Vector2, player: CharacterBody2D) -> bool:
	var check_pos = hit_position
	var map_coords: Vector2i = local_to_map(to_local(check_pos))
	
	print(map_coords)
	
	if map_coords == Vector2i(0, 8):
		erase_cell(map_coords)
		player.global_position = marker.global_position
		player.velocity = Vector2.ZERO
		return true
		
	if map_coords == Vector2i(13, 53):
		show_win_screen()
		return true
		
	return false
