extends CharacterBody2D

const SPEED = 11000
const JUMP_VELOCITY = -400.0

@export var max_jumps: int = 2
var jumps_made: int = 0
var was_w_pressed: bool = false

@onready var sprite_2d: AnimatedSprite2D = $Sprite2D

func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity += get_gravity() * delta
	else:
		jumps_made = 0

	var is_w_pressed := Input.is_key_pressed(KEY_W)
	if is_w_pressed and not was_w_pressed and jumps_made < max_jumps:
		velocity.y = JUMP_VELOCITY
		jumps_made += 1
	was_w_pressed = is_w_pressed

	var direction := float(Input.is_key_pressed(KEY_D)) - float(Input.is_key_pressed(KEY_A))
	if direction != 0:
		velocity.x = direction * SPEED
	else:
		velocity.x = move_toward(velocity.x, 0, SPEED)

	move_and_slide()

	for i in get_slide_collision_count():
		var collision = get_slide_collision(i)
		var collider = collision.get_collider()
		if collider is TileMapLayer and collider.has_method("check_tile_hit"):
			collider.check_tile_hit(collision.get_position(), collision.get_normal(), self)
			break

	if direction != 0:
		sprite_2d.flip_h = direction < 0

	if velocity.y < 0:
		sprite_2d.play("jump_for_fr")
	elif velocity.y > 0:
		sprite_2d.play("fall_for_fr")
	elif direction != 0 and is_on_floor():
		sprite_2d.play("run_for_fr")
	elif direction == 0 and is_on_floor():
		sprite_2d.play("idle_for_fr")
