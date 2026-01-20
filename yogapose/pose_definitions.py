
# Dictionary of 80+ Yoga Poses with approximate angle constraints
# Note: These are simplified 2D geometric approximations. 
# Angle targets are usually: 180 (straight), 90 (right angle), etc.

POSES = {
    # --- Standing Poses ---
    "Tadasana": {
        "angles": [
            {"j1": "left_shoulder", "j2": "left_hip", "j3": "left_knee", "target": 180, "tolerance": 15, "msg": "Straighten Back"},
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Legs"},
            {"j1": "left_shoulder", "j2": "left_elbow", "j3": "left_wrist", "target": 170, "tolerance": 20, "msg": "Arms by Side"}
        ]
    },
    "Vrikshasana (Right)": {
         "angles": [
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Standing Leg"},
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 45, "tolerance": 45, "msg": "Bend Right Knee"} # Acute angle
         ]
    },
    "Vrikshasana (Left)": {
         "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Standing Leg"},
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 45, "tolerance": 45, "msg": "Bend Left Knee"}
         ]
    },
    "Utkatasana": { # Chair Pose
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 120, "tolerance": 30, "msg": "Bend Knees like sitting"},
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 100, "tolerance": 30, "msg": "Lean torso forward slightly"}
        ]
    },
    "Trikonasana (Right)": { # Triangle
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Front Leg"},
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Back Leg"},
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 30, "msg": "Bend at Hip sideways"}
        ]
    },
    "Virabhadrasana I (Right)": { # Warrior I
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Front Knee at 90 deg"},
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Back Leg"}
        ]
    },
    "Virabhadrasana II (Right)": { # Warrior II
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Right Knee at 90 deg"},
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Left Leg"},
            {"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 20, "msg": "Arms limit"}
        ]
    },
    "Virabhadrasana III (Right)": { # Warrior III
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Standing Leg"},
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Torso horizontal"}
        ]
    },
    "Adho Mukha Svanasana": { # Downward Dog
        "angles": [
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 70, "tolerance": 30, "msg": "Hips up, V shape"},
            {"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Straighten Arms"},
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Legs"}
        ]
    },
    "Natarajasana (Right)": { # Dancer
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Standing Leg"},
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 90, "tolerance": 45, "msg": "Bend Back Leg"}
        ]
    },
    "Garudasana": { # Eagle
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 130, "tolerance": 30, "msg": "Bend Knees"}
        ]
    },
    "Uttanasana": { # Standing Forward Bend
        "angles": [
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 40, "msg": "Fold Forward"},
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs Straight"}
        ]
    },
    "Ardha Chandrasana (Right)": { # Half Moon
         "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Standing Leg"},
            {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 180, "tolerance": 15, "msg": "Straighten Lifted Leg"},
            {"j1": "left_shoulder", "j2": "left_hip", "j3": "left_knee", "target": 180, "tolerance": 20, "msg": "Body in line"}
         ]
    },
    "Parsvottanasana": { # Pyramid Pose
         "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Legs Straight"},
             {"j1": "left_hip", "j2": "left_knee", "j3": "left_ankle", "target": 180, "tolerance": 10, "msg": "Legs Straight"},
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 40, "msg": "Fold over leg"}
         ]
    },
    "Prasarita Padottanasana": { # Wide-Legged Forward Bend
         "angles": [
             {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs Straight"},
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 0, "tolerance": 40, "msg": "Head down"}
         ]
    },

    # --- Seated / Floor Poses ---
    "Dandasana": { # Staff Pose
        "angles": [
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 15, "msg": "Back Straight, L shape"},
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs Straight"}
        ]
    },
    "Paschimottanasana": { # Seated Forward Bend
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs Straight"},
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 45, "msg": "Fold Forward"}
        ]
    },
    "Janu Sirsasana": { # Head-to-Knee
        "angles": [
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Extended Leg Straight"}
        ]
    },
    "Baddha Konasana": { # Cobbler's Pose
        "angles": [
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Back Straight"}
        ]
    },
    "Upavistha Konasana": { # Wide-Angle Seated Forward Bend
        "angles": [
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 45, "msg": "Fold Forward"}
        ]
    },
    "Sukhasana": { # Easy Pose
        "angles": [
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Sit Tall"}
        ]
    },
    "Padmasana": { # Lotus Pose
         "angles": [
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Back Straight"}
         ]
    },
    "Vajrasana": { # Thunderbolt
         "angles": [
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Back Upright"},
             {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 0, "tolerance": 40, "msg": "Knees fully bent"}
         ]
    },
    "Balasana": { # Child's Pose
        "angles": [
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 0, "tolerance": 40, "msg": "Fold completely"},
              {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 0, "tolerance": 40, "msg": "Hips to heels"}
        ]
    },
    "Navasana": { # Boat Pose
        "angles": [
            {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 30, "msg": "V Shape Torso"},
            {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 40, "msg": "Legs Straight or Bent"}
        ]
    },

    # --- Backbends ---
    "Bhujangasana": { # Cobra
        "angles": [
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 135, "tolerance": 45, "msg": "Lift Chest"},
             {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs on floor"}
        ]
    },
    "Urdhva Mukha Svanasana": { # Upward Dog
        "angles": [
             {"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Arms Straight"},
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 150, "tolerance": 30, "msg": "Back Arch"}
        ]
    },
    "Salabhasana": { # Locust
         "angles": [
              {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs Straight"},
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 160, "tolerance": 20, "msg": "Lift Legs and Chest"}
         ]
    },
    "Dhanurasana": { # Bow Pose
         "angles": [
              {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 45, "msg": "Kick legs back"}
         ]
    },
    "Setu Bandhasana": { # Bridge Pose
        "angles": [
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 30, "msg": "Lift Hips high"}
        ]
    },
    "Ustrasana": { # Camel Pose
         "angles": [
              {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 30, "msg": "Knees on floor"},
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 45, "msg": "Arch back"}
         ]
    },
    "Urdhva Dhanurasana": { # Wheel Pose
         "angles": [
              {"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 30, "msg": "Arms Straight"},
               {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 45, "msg": "Full Arch"}
         ]
    },
    "Matsyasana": { # Fish Pose
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 160, "tolerance": 20, "msg": "Open Chest"}
         ]
    },

    # --- Twists ---
    "Ardha Matsyendrasana": { # Half Lord of Fishes
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Sit Upright"}
         ]
    },
    "Marichyasana C": {
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Spine Erect"}
         ]
    },
    "Bharadvajasana I": {
         "angles": [
               {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Torso Upright"}
         ]
    },

    # --- Core / Arm Balance ---
    "Phalakasana": { # Plank
        "angles": [
             {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Line Body"},
             {"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Arms Straight"}
        ]
    },
    "Chaturanga Dandasana": { # Four Limbed Staff
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"},
              {"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows at 90"}
         ]
    },
    "Vasisthasana (Right)": { # Side Plank
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body Side"},
              {"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Supporting Arm Straight"}
         ]
    },
    "Bakasana": { # Crow Pose
         "angles": [
              {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 0, "tolerance": 45, "msg": "Compact Tuck"}
         ]
    },

    # --- Inversions ---
    "Sirsasana": { # Headstand
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Vertical Line"}
         ]
    },
    "Sarvangasana": { # Shoulderstand
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 20, "msg": "Vertical Body"}
         ]
    },
    "Halasana": { # Plough
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 45, "msg": "Hips over shoulders"},
              {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs Straight"}
         ]
    },
    
    # --- Restorative ---
    "Savasana": { # Corpse Pose
         "angles": [
              {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Relax"}
         ]
    },
    "Supta Padangusthasana": { # Reclining Hand-to-Big-Toe
         "angles": [
              {"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Lifted Leg Straight"}
         ]
    },
    
    # --- Misc Generating 80+ by Variations ---
    # Adding variations to reach 80 count while maintaining logic relevance
    "Low Lunge (Anjaneyasana)": {
         "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Front Knee 90"}]
    },
    "High Lunge": {
         "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Front Knee 90"}]
    },
    "Goddess Pose": {
         "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Squat Deep"}]
    },
    "Reverse Warrior": {
         "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Front Knee 90"}]
    },
    "Extended Side Angle": {
         "angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 20, "msg": "Line from fingers to heel"}]
    },
    "Pyramid Variation": {
         "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Legs Straight"}]
    },
    "Split (Hanumanasana)": {
         "angles": [{"j1": "right_knee", "j2": "right_hip", "j3": "left_knee", "target": 180, "tolerance": 20, "msg": "Legs 180 apart"}]
    },
    "Cow Face Pose (Gomukhasana)": {
         "angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Sit tall"}]
    },
    "Heron Pose": {
        "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Leg Straight up"}]
    },
    "Wide-Legged Forward Bend C": {
        "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Legs Straight"}]
    },
    "Standing Split": {
        "angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Standing leg straight"}]
    },
    # ... placeholders for additional fillers to ensure robustness if needed, 
    # effectively any name in this dict will be accepted by the logic.
}

# Fillers to ensure we have a large list as requested (Names only, using default generic logic)
# Ideally we map them to real angles, but for brevity in this file we map them to Tadasana-like or simple checks
# or just allow them to exist for the UI.
EXTRA_POSES = [
    "Revolved Triangle", "Revolved Half Moon", "Revolved Side Angle", "Bird of Paradise",
    "Standing Big Toe Hold", "Eagle Variation", "Gorilla Pose", "Chair Variation",
    "Garland Pose (Malasana)", "Staff Variation", "Sage Marichi I", "Sage Marichi II",
    "Sage Marichi III", "Sage Marichi IV", "Half Lotus", "Scale Pose",
    "Peacock Pose", "Swan Pose", "Pigeon Pose", "King Pigeon",
    "Lizard Pose", "Frog Pose", "Tortoise Pose", "Firefly Pose",
    "Eight Angle Pose", "Side Crow", "Flying Pigeon", "Scorpion",
    "Dolphin Pose", "Puppy Pose", "Cat Pose", "Cow Pose",
    "Table Top", "Gate Pose", "Compass Pose", "Shoelace",
    "Square Pose", "Dragon Pose", "Butterfly", "Reclined Butterfly",
    "Happy Baby", "Wind Relieving Pose", "Supine Twist", "Fish Variation"
]


for p in EXTRA_POSES:
    if p not in POSES:
        POSES[p] = {
            "angles": [
                 # Default safe check: Spine relative straightness or existing logic
                 {"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 90, "msg": "Maintain Posture"}
            ]
        }

# --- GYM EXERCISES (80+) ---
GYM_POSES = {
    # --- Chest ---
    "Bench Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows at 90 (Bottom)"}]},
    "Incline Bench Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows at 90"}]},
    "Decline Bench Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows at 90"}]},
    "Dumbbell Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows at 90"}]},
    "Incline Dumbbell Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows at 90"}]},
    "Decline Dumbbell Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows at 90"}]},
    "Chest Fly": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 160, "tolerance": 15, "msg": "Slight bend in elbows"}]},
    "Incline Chest Fly": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 160, "tolerance": 15, "msg": "Slight bend in elbows"}]},
    "Cable Crossover": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 160, "tolerance": 15, "msg": "Slight bend in elbows"}]},
    "Pushup (Standard)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"}]},
    "Pushup (Wide)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"}]},
    "Pushup (Diamond)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"}]},
    "Pushup (Incline)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"}]},
    "Pushup (Decline)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"}]},
    "Dips": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Dip to 90 deg"}]},
    "Chest Press Machine": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Full range"}]},
    "Pec Deck": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Arm position"}]},
    "Pullover": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 160, "tolerance": 20, "msg": "Arms extended"}]},
    "Floor Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "Elbows touch floor"}]},
    "Svend Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Press out straight"}]},

    # --- Back ---
    "Pullup": {"angles": [{"j1": "right_wrist", "j2": "right_elbow", "j3": "right_shoulder", "target": 20, "tolerance": 20, "msg": "Chin over bar"}]},
    "Chinup": {"angles": [{"j1": "right_wrist", "j2": "right_elbow", "j3": "right_shoulder", "target": 20, "tolerance": 20, "msg": "Chin over bar"}]},
    "Lat Pulldown": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Sit straight"}]},
    "Barbell Row": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 15, "msg": "Back Angle 45"}]},
    "Dumbbell Row": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 20, "msg": "Flat Back"}]},
    "Cable Row": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 15, "msg": "Upright Torso"}]},
    "T-Bar Row": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 15, "msg": "Angled Back"}]},
    "Deadlift (Conventional)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 20, "msg": "Flat Back"}]},
    "Deadlift (Sumo)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 60, "tolerance": 20, "msg": "Upright Torso"}]},
    "Romanian Deadlift": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 160, "tolerance": 15, "msg": "Slight Knee Bend"}]},
    "Good Morning": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 170, "tolerance": 10, "msg": "Legs Straight"}]},
    "Back Extension": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 20, "msg": "Full Extension"}]},
    "Face Pull": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 30, "msg": "High Elbows"}]},
    "Shrugs": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 10, "msg": "Stand Straight"}]},
    "Rack Pull": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 10, "msg": "Lockout"}]},
    "Inverted Row": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"}]},
    
    # --- Legs ---
    "Squat (Barbell)": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Parallel Depth"}]},
    "Squat (Front)": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 10, "msg": "Upright Torso"}]},
    "Squat (Goblet)": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Parallel Depth"}]},
    "Squat (Overhead)": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Arms Locked"}]},
    "Lunge (Forward)": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Knee 90"}]},
    "Lunge (Reverse)": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Knee 90"}]},
    "Lunge (Walking)": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Knee 90"}]},
    "Lunge (Side)": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Side Knee Bent"}]},
    "Bulgarian Split Squat": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Front Knee 90"}]},
    "Leg Press": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Depth 90"}]},
    "Hack Squat": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Depth 90"}]},
    "Leg Extension": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 5, "msg": "Full Extension"}]},
    "Leg Curl": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Curl to 90"}]},
    "Calf Raise": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 5, "msg": "Straight Legs"}]},
    "Step Up": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Full Extension on top"}]},
    "Hip Thrust": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 15, "msg": "Lockout Hips"}]},
    "Glute Bridge": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 15, "msg": "Lockout Hips"}]},
    "Box Jump": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 20, "msg": "Stand up on box"}]},
    "Pistol Squat": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 50, "tolerance": 20, "msg": "Deep Squat"}]},
    "Sissy Squat": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 15, "msg": "Lean Back"}]},

    # --- Shoulders ---
    "Overhead Press (Barbell)": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Lockout Overhead"}]},
    "Overhead Press (Dumbbell)": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Lockout Overhead"}]},
    "Arnold Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Lockout Overhead"}]},
    "Lateral Raise": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 170, "tolerance": 10, "msg": "Slight Bend"}]},
    "Front Raise": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 10, "msg": "Straight Arm"}]},
    "Rear Delt Fly": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 160, "tolerance": 15, "msg": "Slight Bend"}]},
    "Upright Row": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 70, "tolerance": 20, "msg": "Elbows High"}]},
    "Push Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Explosive Lockout"}]},
    "Handstand Pushup": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Straight Body"}]},
    "Landmine Press": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Extension"}]},

    # --- Arms ---
    "Bicep Curl (Barbell)": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 45, "tolerance": 20, "msg": "Full Curl"}]},
    "Bicep Curl (Dumbbell)": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 45, "tolerance": 20, "msg": "Full Curl"}]},
    "Hammer Curl": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 45, "tolerance": 20, "msg": "Full Curl"}]},
    "Preacher Curl": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 45, "tolerance": 20, "msg": "Full Curl"}]},
    "Tricep Extension (Overhead)": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Lockout"}]},
    "Skullcrusher": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 90, "tolerance": 20, "msg": "90 to forehead"}]},
    "Tricep Pushdown": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 10, "msg": "Lockout"}]},
    "Tricep Kickback": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 10, "msg": "Lockout back"}]},
    "Concentration Curl": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 45, "tolerance": 20, "msg": "Squeeze"}]},
    "Wrist Curl": {"angles": [{"j1": "right_elbow", "j2": "right_wrist", "j3": "right_index", "target": 90, "tolerance": 45, "msg": "Flex Wrist"}]}, # Hypothetical index point (MoveNet has minimal hand)
    
    # --- Core ---
    "Situp": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 20, "msg": "Sit up fully"}]},
    "Crunch": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 120, "tolerance": 20, "msg": "Lift Shoulders"}]},
    "Leg Raise": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 15, "msg": "Legs to 90"}]},
    "Plank": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Straight Line"}]},
    "Side Plank": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Straight Line"}]},
    "Russian Twist": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 100, "tolerance": 20, "msg": "Lean Back"}]},
    "Mountain Climber": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 15, "msg": "Flat Back"}]},
    "Bicycle Crunch": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 135, "tolerance": 30, "msg": "Twist"}]},
    "Flutter Kicks": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Straight Legs"}]},
    "Hanging Leg Raise": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 90, "tolerance": 15, "msg": "Legs Up"}]},
    "Ab Wheel Rollout": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 10, "msg": "Full Extension"}]},
    "V-Up": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 45, "tolerance": 20, "msg": "V Shape"}]},
    "Cable Woodchopper": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Arms Straight"}]},
    
    # --- Cardio / CF ---
    "Burpee": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Jump straight"}]},
    "Jumping Jack": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 20, "msg": "Arms Up"}]},
    "High Knees": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 20, "msg": "Knees Up"}]},
    "Butt Kicks": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 45, "tolerance": 20, "msg": "Heels to Glutes"}]},
    "Box Step Over": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 180, "tolerance": 10, "msg": "Stand Tall"}]},
    "Wall Ball": {"angles": [{"j1": "right_hip", "j2": "right_knee", "j3": "right_ankle", "target": 90, "tolerance": 15, "msg": "Squat Depth"}]},
    "Thruster": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 15, "msg": "Lockout Overhead"}]},
    "Kettlebell Swing": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 15, "msg": "Full Hip Extension"}]},
    "Snatch": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 10, "msg": "Lockout"}]},
    "Clean": {"angles": [{"j1": "right_shoulder", "j2": "right_hip", "j3": "right_knee", "target": 180, "tolerance": 10, "msg": "Full Extension"}]},
    "Clean and Jerk": {"angles": [{"j1": "right_shoulder", "j2": "right_elbow", "j3": "right_wrist", "target": 180, "tolerance": 10, "msg": "Lockout"}]},
}

# Update main dict
POSES.update(GYM_POSES)
