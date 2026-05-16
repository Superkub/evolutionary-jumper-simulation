import pygame
import Box2D
from Box2D.b2 import world, polygonShape, staticBody, dynamicBody, circleShape
import random
import math

# Screen configuration
PPM = 30.0  # Pixels Per Meter (Scaling factor)
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
TARGET_FPS = 60
TIME_STEP = 1.0 / TARGET_FPS

# Physics
BODY_MASK = 0x0001  # 0000000000000001
LEGS_MASK  = 0x0002  # 0000000000000010
WALLS_MASK   = 0x0004  # 0000000000000100
EMPTY_MASK   = 0x0008  # 0000000000001000

class JumperAgent: 
    def __init__(self, genome = None, color = None, position=None):
        self.__map_genome_to_agent(genome, color)
        self._create_body()
        self.jumped = False

    def __map_genome_to_agent(self, genome, color):
        if genome is None:
            print("Genome was None, creating a random jumper agent")
            self.color = (random.uniform(0,255),random.uniform(0,255),random.uniform(0,255))
            self.angle = random.uniform(0,1)
            self.force = 1
            self.width= 0.4 + random.uniform(-0.1,0.1)
            self.height = 0.4 + random.uniform(-0.1,0.1)
        else:
            self.color = (color[0],color[1],color[2])
            self.angle = genome[0]
            self.force = genome[1]
            self.width = 0.4 + genome[2] * 0.2      
            self.height = 0.4 + genome[3] * 0.2

    def _create_body(self):
        """
        Creates the body of the agent
        """
        position=(2, 2)
        self.box_body = physics_world.CreateDynamicBody(position=position,fixedRotation=True)
        self.box_body.angularDamping = 1
        box_shape = polygonShape(box=(self.width, self.height))
        fixture_def = Box2D.b2FixtureDef(
            shape=box_shape,
            density=1,
            filter=Box2D.b2Filter(
                categoryBits=LEGS_MASK,
                maskBits=WALLS_MASK  
            ),
            friction=1,
            restitution=0.5
        )

        self.box_body.CreateFixture(fixture_def)
        circle_shape = Box2D.b2CircleShape(pos=(-self.width/2, self.height/2), radius=0.5) # Offset by 2 units
        self.box_body.CreateFixture(
            shape=circle_shape, 
            density=0.0,     # Does not affect mass/inertia
            isSensor=True    # Does not physically collide with other objects
        )
        circle_shape = Box2D.b2CircleShape(pos=(self.width/2, self.height/2), radius=0.5) # Offset by 2 units
        self.box_body.CreateFixture(
            shape=circle_shape, 
            density=0.0,     # Does not affect mass/inertia
            isSensor=True    # Does not physically collide with other objects
        )

        circle_fixture_def = Box2D.b2FixtureDef(
            shape=circle_shape,
            density=1,
            filter=Box2D.b2Filter(
                categoryBits=BODY_MASK,
                maskBits=WALLS_MASK  # Player only hits Walls
            ),
            friction=1
        )

        self.leg_parts = []
        position=(position[0] -0.7, position[1])
        self.leg_bodys = physics_world.CreateDynamicBody(position=position,angle=0.2 * Box2D.b2.pi)
        self.leg_bodys.CreateCircleFixture(radius =0.1, density=1, friction=1, restitution = 0.5, categoryBits=LEGS_MASK, maskBits=WALLS_MASK)
        self.leg_parts.append(self.leg_bodys)

        position=(position[0] -0.2, position[1])
        self.leg_bodys2 = physics_world.CreateDynamicBody(position=position,angle=0.2 * Box2D.b2.pi)
        self.leg_bodys2.CreateCircleFixture(radius =0.1, density=1, friction=1, restitution = 0.5, categoryBits=LEGS_MASK, maskBits=WALLS_MASK)
        self.leg_parts.append(self.leg_bodys2)

        position=(position[0] + 0.7, position[1])
        self.leg_bodys3 = physics_world.CreateDynamicBody(position=position,angle=-0.2 * Box2D.b2.pi)
        self.leg_bodys3.CreateCircleFixture(radius =0.1, density=1, friction=1, restitution = 0.5, categoryBits=LEGS_MASK, maskBits=WALLS_MASK)
        self.leg_parts.append(self.leg_bodys3)

        position=(position[0] + 0.2, position[1])
        self.leg_bodys4 = physics_world.CreateDynamicBody(position=position,angle=-0.2 * Box2D.b2.pi)
        self.leg_bodys4.CreateCircleFixture(radius =0.1, density=1, friction=1, restitution = 0.5, categoryBits=LEGS_MASK, maskBits=WALLS_MASK)
        self.leg_parts.append(self.leg_bodys4)

        self.joints = []

        self.joint = physics_world.CreateRevoluteJoint(
            bodyA=self.box_body,
            bodyB=self.leg_bodys,
            localAnchorA=(-self.width, -self.height),
            localAnchorB=(0.3, -0.5),
            collideConnected=False
        )
        self.joints.append(self.joint)

        self.joint2 = physics_world.CreateRevoluteJoint(
            bodyA=self.leg_bodys,
            bodyB=self.leg_bodys2,
            localAnchorA=(0, 0),
            localAnchorB=(-0.1, 0.5),
            collideConnected=False
        )
        self.joints.append(self.joint2)

        self.joint3 = physics_world.CreateRevoluteJoint(
            bodyA=self.box_body,
            bodyB=self.leg_bodys3,
            localAnchorA=(self.width, -self.height),
            localAnchorB=(-0.3, -0.5),
            collideConnected=False
        )
        self.joints.append(self.joint3)

        self.joint4 = physics_world.CreateRevoluteJoint(
            bodyA=self.leg_bodys3,
            bodyB=self.leg_bodys4,
            localAnchorA=(0, 0),
            localAnchorB=(0.1, 0.5),
            collideConnected=False
        )
        self.joints.append(self.joint4)

    def _create_joints(self):
        self.joint = physics_world.CreateRevoluteJoint(
            bodyA=self.box_body,
            bodyB=self.leg_body,
            localAnchorA=(-0.5, -0.4),
            localAnchorB=(0, 0.5),
            collideConnected=False
        )
        pass

    def _render_body(self, target_position=(0,0)):
        # Render the legs
        for body in self.leg_parts:
            for fixture in body.fixtures:
                shape = fixture.shape
                #points = to_pygame_coords(shape.vertices, self.leg_bodys.transform)
                x = body.transform.position.x * PPM
                y = SCREEN_HEIGHT - (body.transform.position.y * PPM) # Invert Y for Pygame
                pygame.draw.circle(screen, self.color, (x,y), shape.radius * PPM)
                pass 

        # Draw lines between leg parts
        x1 = self.leg_parts[0].transform.position.x * PPM
        y1 = SCREEN_HEIGHT - (self.leg_parts[0].transform.position.y * PPM) # Invert Y for Pygame
        x2 = self.joint.anchorA.x * PPM
        y2 = SCREEN_HEIGHT - (self.joint.anchorA.y * PPM) # Invert Y for Pygame
        pygame.draw.line(screen, self.color,(x1,y1),(x2,y2), int(0.2*PPM))

        x2 = self.leg_parts[1].transform.position.x * PPM
        y2 = SCREEN_HEIGHT - (self.leg_parts[1].transform.position.y * PPM) # Invert Y for Pygame
        pygame.draw.line(screen, self.color,(x1,y1),(x2,y2), int(0.2*PPM))

        # Draw lines between leg parts
        x1 = self.leg_parts[2].transform.position.x * PPM
        y1 = SCREEN_HEIGHT - (self.leg_parts[2].transform.position.y * PPM) # Invert Y for Pygame
        x2 = self.joint3.anchorA.x * PPM
        y2 = SCREEN_HEIGHT - (self.joint3.anchorA.y * PPM) # Invert Y for Pygame
        pygame.draw.line(screen, self.color,(x1,y1),(x2,y2), int(0.2*PPM))


        x2 = self.leg_parts[3].transform.position.x * PPM
        y2 = SCREEN_HEIGHT - (self.leg_parts[3].transform.position.y * PPM) # Invert Y for Pygame
        pygame.draw.line(screen, self.color,(x1,y1),(x2,y2), int(0.2*PPM))

        # Render the main body and eyes
        target_position_pixel = (target_position[0] * PPM, SCREEN_HEIGHT-target_position[1]* PPM)
        for fixture in self.box_body.fixtures:
            shape = fixture.shape
            if shape.type == 0:
                # Render the eyes
                pos = self.box_body.GetWorldPoint(shape.pos) * PPM
                pos[1] = SCREEN_HEIGHT - pos[1]
                
                look_at_vector = Box2D.b2Vec2(target_position_pixel[0]-pos[0], target_position_pixel[1]-pos[1])
                look_at_vector.Normalize()

                pygame.draw.circle(screen, (255,255,255), pos, 0.15 * PPM)
                pygame.draw.circle(screen, (0,0,0), pos + look_at_vector * PPM * 0.04, 0.1 * PPM)

            else:
                # Render the body
                points = to_pygame_coords(shape.vertices, self.box_body.transform)
                pygame.draw.polygon(screen, self.color, points)

    def _render_joints(self):
        # Optional, useful for debugging
        for joint in self.joints:
            x = joint.anchorA.x * PPM
            y = SCREEN_HEIGHT - (joint.anchorA.y * PPM) # Invert Y for Pygame
            pygame.draw.circle(screen, (255,0,0),(x,y), 0.05 * PPM)

    def render(self, target_position=(5,2)):
        self._render_body(target_position)
        #self._render_joints()

    def get_position(self):
        # Used by the objective function
        return self.box_body.transform.position

    def Jump(self):
        self.jumped = True
        angle = self.angle * 2* Box2D.b2_pi
        x = math.cos(angle)
        y = math.sin(angle)
        jump_vector = Box2D.b2Vec2(x,y)
        jump_vector.Normalize()
        if self.force > 1.1:
            raise Exception("Illegal force, check whether the genome[1] has a value higher than 1, this is not allowed")
        strength = (self.width * self.height) * self.force * 8000
        self.box_body.ApplyForceToCenter(jump_vector * strength, True)

def to_pygame_coords(vertices, body_transform):
    """
    Helper to convert Box2D world vertices to Pygame screen pixels.
    """
    pygame_vertices = []
    for v in vertices:
        # Apply body rotation/translation, scale to pixels
        world_v = body_transform * v
        x = world_v[0] * PPM
        y = SCREEN_HEIGHT - (world_v[1] * PPM) # Invert Y for Pygame
        pygame_vertices.append((x, y))
    return pygame_vertices


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
# --- Initialize Box2D World ---
physics_world = world(gravity=(0, -10), doSleep=True)

class Game:
    def __init__(self, obstacle_height=-6, simulate_for_seconds = 10):
        # --- Initialize Pygame ---
        #pygame.init()
        # Manual initialization is quicker
        pygame.display.init()
        pygame.mixer.pre_init(frequency=44100, size=-16, channels=2,  
                      allowedchanges=pygame.AUDIO_ALLOW_ANY_CHANGE)
        pygame.mixer.init()
        pygame.font.init() 

        global screen
        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        global clock
        clock = pygame.time.Clock()
        self.obstacle_height = obstacle_height
        self.simulate_for_seconds = simulate_for_seconds
        self.reset_box2D_world()
        
    def reset_box2D_world(self):
        # --- Initialize Box2D World ---
        global physics_world
        physics_world = world(gravity=(0, -10), doSleep=True)

        # 1. Create the Static Floor
        # Position is in meters: (center_x, center_y)
        self.floor_body = physics_world.CreateStaticBody(position=(SCREEN_WIDTH / (2 * PPM), 1))
        floor_shape = polygonShape(box=(SCREEN_WIDTH / (2 * PPM), 1)) # Half-width, half-height

        fixture_def_floor = Box2D.b2FixtureDef(
            shape=floor_shape,
            density=1,
            filter=Box2D.b2Filter(
                categoryBits=WALLS_MASK
            )
        )

        self.floor_body.CreateFixture(fixture_def_floor)

        # obstacle
        self.obstacle_body = physics_world.CreateStaticBody(position=(8, self.obstacle_height))
        self.obstacle_body.CreateFixture(shape = polygonShape(box=(2.0,8.0)),filter=Box2D.b2Filter(
                categoryBits=WALLS_MASK
            ))


        # Create target flagpole
        self.target_body = physics_world.CreateStaticBody(position=(20, 2.5))
        target_shape = polygonShape(box=(0.04,0.5))
        self.target_body.CreateFixture(shape = target_shape, density = 1)
        flag_vertices = [
            Box2D.b2Vec2(-0.4, 0.4),
            Box2D.b2Vec2(0, 0.5),
            Box2D.b2Vec2(0, 0.3)
        ]
        
        shapes=polygonShape(vertices=flag_vertices)
        self.target_body.CreateFixture(
            shape=shapes, 
            density=0.0,     # Does not affect mass/inertia
            isSensor=True    # Does not physically collide with other objects
        )
        

    def _objective_function(self, agent_position, target_position):
        distance = (agent_position - target_position).length
        return -distance

    def increase_difficulty(self):
        self.obstacle_height += 0.2
        if self.obstacle_height > 8:
            self.obstacle_height = 8
        
    def evaluate(self, population, warmup = 2, simulation_speed = 1, generation : str = "NONE"):
        """
        Creates jumper agents from a population
        population needs to be a container holding individuals 
        warmup -> seconds to wait before jumping
        simulation_speed -> hacky way to speed up the simulation, use with care (not the way when optimizing)
        generation -> string for depicting the generation number on screen
        """
        # Pygame text
        pygame.display.set_caption('Jumper Agent Evolution')
        font = pygame.font.Font('freesansbold.ttf', 16)
        text = font.render(f'Generation {generation}', True, (0,0,0))
        textRect = text.get_rect()
        textRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 8)

        # Increasing the difficulty of the world
        self.increase_difficulty()
        self.reset_box2D_world()

        # Generate agents based on population
        agents = []
        if population is not None:
            for i, ind in enumerate(population):
                agents.append(JumperAgent(ind.genome, ind.rgb))
        else:
            print("ERROR: Population was None, displaying 20 random agents instead")
            for i in range(20):
                agents.append(JumperAgent())

        simulation_time = 0
        warmup_time = 0

        # Actual game Loop
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            screen.fill((100, 200, 255)) # Clear screen with dark gray
            screen.blit(text, textRect)

            # Advance Physics Simulation
            physics_world.Step(TIME_STEP, 10, 10)
            simulation_time += TIME_STEP
            warmup_time += TIME_STEP
            for i, agent in enumerate(agents):
                if warmup_time > warmup + i * 0.02 and not agent.jumped:
                    agent.Jump()

            # Render Bodies

            # Agents
            for agent in agents:
                agent.render(self.target_body.transform.position)
            # floor
            for fixture in self.floor_body.fixtures:
                shape = fixture.shape
                points = to_pygame_coords(shape.vertices, self.floor_body.transform)
                color = (0, 200, 0) 
                pygame.draw.polygon(screen, color, points)
            # flag pole
            for fixture in self.target_body:
                shape = fixture.shape
                points = to_pygame_coords(shape.vertices, self.target_body.transform)
                pygame.draw.polygon(screen, (150,0,0),points)
            # obstacle
            for fixture in self.obstacle_body:
                points = to_pygame_coords(fixture.shape.vertices, self.obstacle_body.transform)
                color = (0, 187, 0) 
                pygame.draw.polygon(screen, color, points)

            pygame.display.flip()
            clock.tick(TARGET_FPS * simulation_speed)
            if (simulation_time >= self.simulate_for_seconds):
                break
        
        # Simulation done, evaluate the individuals
        if population is not None:
            for i,agent in enumerate(agents):
                fitness = self._objective_function(agent.get_position(), self.target_body.transform.position)
                population[i].fitness = fitness
        
        def __del__():
            pygame.quit()
    
if __name__ == "__main__":
    for i in range(10):
        random.seed(1)
        g = Game()
        g.evaluate(None)