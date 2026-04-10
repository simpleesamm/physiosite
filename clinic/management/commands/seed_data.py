"""Management command to populate the database with initial demo data."""

from django.core.management.base import BaseCommand

from clinic.models import Condition, ConditionMedia, DisplayGroup, Physio, ServiceCategory

# (condition_name, youtube_id, caption)
# Video IDs are placeholders — replace via admin with real rehab content.
VIDEOS = [
    ('ACL Injury',                    'yS5-p39nHDg', 'ACL Rehab: Phase 1 Exercises'),
    ('ACL Injury',                    '_HJxHSMFMoI', 'Return to Sport Testing After ACL Reconstruction'),
    ('Rotator Cuff Tear',             'VX4AT4G0ry8', 'Rotator Cuff Strengthening Exercises'),
    ('Rotator Cuff Tear',             'WZj-hGCh_14', 'Shoulder Impingement & Rotator Cuff Rehab'),
    ('Ankle Sprain',                  'Uy1O2TZJi6o', 'Ankle Sprain Rehab: Early Stage'),
    ('Chronic Low Back Pain',         'r6EIjQtMRao', 'Low Back Pain: Best Exercises for Relief'),
    ('Chronic Low Back Pain',         'SkSMLOlCfRM', 'Core Stability for Lower Back Pain'),
    ('Carpal Tunnel Syndrome',        'sz9yBmoAJiM', 'Carpal Tunnel Exercises & Nerve Glides'),
    ('Tennis Elbow',                  'QLBXKX1BKTU', 'Tennis Elbow Rehab: Eccentric Loading Protocol'),
    ('Stroke Rehabilitation',         'F0RYhWBfr1c', 'Stroke Recovery: Upper Limb Exercises'),
    ('Stroke Rehabilitation',         'pEPlGREhyG8', 'Gait Retraining After Stroke'),
    ("Parkinson's Disease",           'bMrWqFv_A1Y', "Physiotherapy for Parkinson's Disease"),
    ('COPD Rehabilitation',           'EPcPaLzJ0_4', 'COPD Pulmonary Rehab: Breathing Exercises'),
    ('Post-Heart Attack Rehabilitation', 'mQNpHnmrGJQ', 'Cardiac Rehab: Exercise After a Heart Attack'),
    ('Falls Prevention',              'BkZPpRy0ZNs', 'Balance & Falls Prevention Exercises for Seniors'),
    ('Total Knee Replacement',        'DGE7O_8HHVI', 'Total Knee Replacement: Week 1–2 Exercises'),
    ('Total Knee Replacement',        'k0VKniq3Tic', 'TKR Rehabilitation: Strengthening Phase'),
    ('Total Hip Replacement',         'YnhBFLIpXBk', 'Hip Replacement Recovery Exercises'),
    ('Cancer-Related Fatigue',        'HExHaA-I5nI', 'Exercise During Cancer Treatment'),
    ('Lower Limb Amputation',         'UrSIXRuoaZI', 'Below-Knee Amputee Gait Training'),
]

# Placeholder images using placehold.co (condition_name, image_url, caption)
# Replace via admin with real clinical photos.
IMAGES = [
    ('ACL Injury',
     'https://placehold.co/800x500/1e40af/ffffff?text=ACL+Rehabilitation',
     'ACL rehabilitation session'),
    ('ACL Injury',
     'https://placehold.co/800x500/1d4ed8/ffffff?text=ACL+Brace+Fitting',
     'Post-operative brace fitting'),
    ('Rotator Cuff Tear',
     'https://placehold.co/800x500/1e40af/ffffff?text=Shoulder+Rehab',
     'Shoulder rehabilitation exercise'),
    ('Ankle Sprain',
     'https://placehold.co/800x500/2563eb/ffffff?text=Ankle+Taping',
     'Functional ankle taping technique'),
    ('Stroke Rehabilitation',
     'https://placehold.co/800x500/1e3a8a/ffffff?text=Stroke+Rehab',
     'Upper limb recovery session'),
    ('Stroke Rehabilitation',
     'https://placehold.co/800x500/1d4ed8/ffffff?text=Balance+Training',
     'Balance and gait retraining'),
    ('COPD Rehabilitation',
     'https://placehold.co/800x500/1e40af/ffffff?text=Pulmonary+Rehab',
     'Supervised pulmonary rehab'),
    ('Total Knee Replacement',
     'https://placehold.co/800x500/2563eb/ffffff?text=TKR+Rehab',
     'Post-TKR physiotherapy session'),
    ('Falls Prevention',
     'https://placehold.co/800x500/1e3a8a/ffffff?text=Balance+Training',
     'Balance board exercise for older adults'),
    ('Chronic Low Back Pain',
     'https://placehold.co/800x500/1d4ed8/ffffff?text=Back+Rehab',
     'Core stabilisation exercises'),
    ('Carpal Tunnel Syndrome',
     'https://placehold.co/800x500/1e40af/ffffff?text=Hand+Therapy',
     'Hand therapy and nerve gliding'),
    ('Cancer-Related Fatigue',
     'https://placehold.co/800x500/1e3a8a/ffffff?text=Oncology+Rehab',
     'Graded exercise therapy session'),
]

_PX2 = '?auto=compress&cs=tinysrgb&w=800&h=500&fit=crop'

# Condition-level hero/card images (condition_name → Pexels URL)
CONDITION_IMAGES = {
    # Orthopedic
    'ACL Injury':              f'https://images.pexels.com/photos/841130/pexels-photo-841130.jpeg{_PX2}',
    'Rotator Cuff Tear':       f'https://images.pexels.com/photos/1552251/pexels-photo-1552251.jpeg{_PX2}',
    'Ankle Sprain':            f'https://images.pexels.com/photos/3822622/pexels-photo-3822622.jpeg{_PX2}',
    'Knee Osteoarthritis':     f'https://images.pexels.com/photos/3823489/pexels-photo-3823489.jpeg{_PX2}',
    'Hip Fracture':            f'https://images.pexels.com/photos/3823488/pexels-photo-3823488.jpeg{_PX2}',
    # Hand & Upper Limb
    'Carpal Tunnel Syndrome':  f'https://images.pexels.com/photos/7659566/pexels-photo-7659566.jpeg{_PX2}',
    'Tennis Elbow':            f'https://images.pexels.com/photos/1552249/pexels-photo-1552249.jpeg{_PX2}',
    'Trigger Finger':          f'https://images.pexels.com/photos/7659570/pexels-photo-7659570.jpeg{_PX2}',
    "De Quervain's Tenosynovitis": f'https://images.pexels.com/photos/7659568/pexels-photo-7659568.jpeg{_PX2}',
    # Amputations
    'Lower Limb Amputation':   f'https://images.pexels.com/photos/4498482/pexels-photo-4498482.jpeg{_PX2}',
    'Upper Limb Amputation':   f'https://images.pexels.com/photos/5452293/pexels-photo-5452293.jpeg{_PX2}',
    # Chronic Pain
    'Chronic Low Back Pain':   f'https://images.pexels.com/photos/3997986/pexels-photo-3997986.jpeg{_PX2}',
    'Fibromyalgia':            f'https://images.pexels.com/photos/3807517/pexels-photo-3807517.jpeg{_PX2}',
    'Complex Regional Pain Syndrome': f'https://images.pexels.com/photos/3807729/pexels-photo-3807729.jpeg{_PX2}',
    # Neurological
    'Stroke Rehabilitation':   f'https://images.pexels.com/photos/3984340/pexels-photo-3984340.jpeg{_PX2}',
    "Parkinson's Disease":     f'https://images.pexels.com/photos/3823488/pexels-photo-3823488.jpeg{_PX2}',
    'Spinal Cord Injury':      f'https://images.pexels.com/photos/4386466/pexels-photo-4386466.jpeg{_PX2}',
    'Traumatic Brain Injury':  f'https://images.pexels.com/photos/3807729/pexels-photo-3807729.jpeg{_PX2}',
    # Cardiac
    'Post-Heart Attack Rehabilitation': f'https://images.pexels.com/photos/1552249/pexels-photo-1552249.jpeg{_PX2}',
    'Post-Cardiac Surgery':    f'https://images.pexels.com/photos/5452293/pexels-photo-5452293.jpeg{_PX2}',
    'Heart Failure Management': f'https://images.pexels.com/photos/3768916/pexels-photo-3768916.jpeg{_PX2}',
    # Pulmonary
    'COPD Rehabilitation':     f'https://images.pexels.com/photos/3768916/pexels-photo-3768916.jpeg{_PX2}',
    'Asthma Management':       f'https://images.pexels.com/photos/3997986/pexels-photo-3997986.jpeg{_PX2}',
    'Post-COVID Respiratory Rehab': f'https://images.pexels.com/photos/4386466/pexels-photo-4386466.jpeg{_PX2}',
    # Geriatric
    'Falls Prevention':        f'https://images.pexels.com/photos/3823488/pexels-photo-3823488.jpeg{_PX2}',
    'Functional Decline':      f'https://images.pexels.com/photos/3823489/pexels-photo-3823489.jpeg{_PX2}',
    'Osteoporosis Management': f'https://images.pexels.com/photos/3807517/pexels-photo-3807517.jpeg{_PX2}',
    # Oncology
    'Cancer-Related Fatigue':  f'https://images.pexels.com/photos/4386466/pexels-photo-4386466.jpeg{_PX2}',
    'Lymphoedema Management':  f'https://images.pexels.com/photos/7659566/pexels-photo-7659566.jpeg{_PX2}',
    # Post-Surgical
    'Total Knee Replacement':  f'https://images.pexels.com/photos/3984340/pexels-photo-3984340.jpeg{_PX2}',
    'Total Hip Replacement':   f'https://images.pexels.com/photos/5452293/pexels-photo-5452293.jpeg{_PX2}',
    'Spinal Fusion Recovery':  f'https://images.pexels.com/photos/3997986/pexels-photo-3997986.jpeg{_PX2}',
}

DISPLAY_GROUPS = [
    {'name': 'Musculoskeletal & Sports', 'icon': '🦴', 'order': 1},
    {'name': 'Neurological', 'icon': '🧠', 'order': 2},
    {'name': 'Cardiopulmonary', 'icon': '❤️', 'order': 3},
    {'name': 'Special Populations', 'icon': '👥', 'order': 4},
    {'name': 'Post-Surgical', 'icon': '⚕️', 'order': 5},
]

_PX = '?auto=compress&cs=tinysrgb&w=600&h=400&fit=crop'

# Each entry: (group_name, category_name, description, order, image_url)
SERVICE_CATEGORIES = [
    (
        'Musculoskeletal & Sports',
        'Orthopedic Injuries',
        'Rehabilitation for fractures, joint injuries, and sports-related trauma affecting bones, '
        'muscles, and connective tissue.',
        1,
        f'https://images.pexels.com/photos/841130/pexels-photo-841130.jpeg{_PX}',
    ),
    (
        'Musculoskeletal & Sports',
        'Hand & Upper Limb',
        'Specialised therapy for the hand, wrist, elbow, and shoulder — from acute injuries to '
        'post-surgical recovery.',
        2,
        f'https://images.pexels.com/photos/7659566/pexels-photo-7659566.jpeg{_PX}',
    ),
    (
        'Musculoskeletal & Sports',
        'Amputations & Limb Loss',
        'Comprehensive rehabilitation for upper and lower limb amputees, including prosthetic '
        'training and return-to-function programs.',
        3,
        f'https://images.pexels.com/photos/4498482/pexels-photo-4498482.jpeg{_PX}',
    ),
    (
        'Musculoskeletal & Sports',
        'Chronic Pain',
        'Evidence-based management for persistent pain conditions that affect daily function '
        'and quality of life.',
        4,
        f'https://images.pexels.com/photos/3997986/pexels-photo-3997986.jpeg{_PX}',
    ),
    (
        'Neurological',
        'Neurological Conditions',
        'Recovery and function optimisation for conditions affecting the brain, spinal cord, '
        'and peripheral nervous system.',
        1,
        f'https://images.pexels.com/photos/3807729/pexels-photo-3807729.jpeg{_PX}',
    ),
    (
        'Cardiopulmonary',
        'Cardiac Conditions',
        'Supervised exercise and rehabilitation programs following heart attack, surgery, '
        'or chronic cardiac disease.',
        1,
        f'https://images.pexels.com/photos/1552249/pexels-photo-1552249.jpeg{_PX}',
    ),
    (
        'Cardiopulmonary',
        'Pulmonary Conditions',
        'Breathing retraining, exercise tolerance, and self-management strategies for '
        'chronic respiratory conditions.',
        2,
        f'https://images.pexels.com/photos/3768916/pexels-photo-3768916.jpeg{_PX}',
    ),
    (
        'Special Populations',
        'Geriatric Conditions',
        'Falls prevention, strength restoration, and functional independence programs '
        'tailored to older adults.',
        1,
        f'https://images.pexels.com/photos/3823488/pexels-photo-3823488.jpeg{_PX}',
    ),
    (
        'Special Populations',
        'Oncology Rehabilitation',
        'Physical rehabilitation during and after cancer treatment to reduce side effects '
        'and restore function.',
        2,
        f'https://images.pexels.com/photos/4386466/pexels-photo-4386466.jpeg{_PX}',
    ),
    (
        'Post-Surgical',
        'Post-Surgical Rehabilitation',
        'Structured recovery programs following orthopaedic, cardiac, and spinal surgeries '
        'to optimise outcomes.',
        1,
        f'https://images.pexels.com/photos/5452293/pexels-photo-5452293.jpeg{_PX}',
    ),
]

# Each entry: (category_name, condition_name, summary, keywords)
CONDITIONS = [
    # --- Orthopedic Injuries ---
    (
        'Orthopedic Injuries',
        'ACL Injury',
        'Anterior cruciate ligament tears are among the most common sports injuries. '
        'Our program covers acute management through to full return-to-sport.',
        'acl,anterior cruciate ligament,knee,sports,ligament tear,running,football,basketball',
    ),
    (
        'Orthopedic Injuries',
        'Rotator Cuff Tear',
        'Rotator cuff injuries range from tendinopathy to full-thickness tears. '
        'Treatment focuses on pain relief, strength, and shoulder mechanics.',
        'rotator cuff,shoulder,sports injury,tear,throwing,swimming,overhead',
    ),
    (
        'Orthopedic Injuries',
        'Ankle Sprain',
        'Lateral ankle sprains are the most common sporting injury. '
        'We address ligament healing, proprioception, and return to activity.',
        'ankle,sprain,ligament,twist,sports,running,lateral,inversion',
    ),
    (
        'Orthopedic Injuries',
        'Knee Osteoarthritis',
        'Osteoarthritis of the knee causes pain and stiffness. '
        'Physiotherapy reduces pain and can delay or avoid the need for surgery.',
        'knee osteoarthritis,knee pain,arthritis,stiffness,degeneration,OA',
    ),
    (
        'Orthopedic Injuries',
        'Hip Fracture',
        'Hip fractures most commonly affect older adults. '
        'Early physiotherapy is critical for mobility, strength, and fall prevention.',
        'hip fracture,hip,fracture,bone,elderly,fall,femur',
    ),
    # --- Hand & Upper Limb ---
    (
        'Hand & Upper Limb',
        'Carpal Tunnel Syndrome',
        'Compression of the median nerve at the wrist causes pain, numbness, and weakness. '
        'Conservative therapy and post-surgical hand therapy are both available.',
        'carpal tunnel,wrist,hand,nerve,numbness,tingling,median nerve,CTS',
    ),
    (
        'Hand & Upper Limb',
        'Tennis Elbow',
        'Lateral epicondylalgia causes outer elbow pain with gripping activities. '
        'Our therapists use loading programs, manual therapy, and activity modification.',
        'tennis elbow,elbow,lateral epicondylitis,epicondylalgia,repetitive strain,forearm',
    ),
    (
        'Hand & Upper Limb',
        'Trigger Finger',
        'Stenosing tenosynovitis causes the finger to catch or lock when bending. '
        'Treatment includes splinting, exercises, and post-injection or post-surgical rehab.',
        'trigger finger,finger,tendon,locking,catching,hand,tenosynovitis',
    ),
    (
        'Hand & Upper Limb',
        'De Quervain\'s Tenosynovitis',
        'Inflammation of the tendons on the thumb side of the wrist causes pain with '
        'gripping and pinching. Common in new parents and repetitive hand workers.',
        'de quervain,thumb,wrist,tendon,tenosynovitis,new mum,pinching',
    ),
    # --- Amputations & Limb Loss ---
    (
        'Amputations & Limb Loss',
        'Lower Limb Amputation',
        'Rehabilitation after below-knee or above-knee amputation focuses on wound care, '
        'shaping, prosthetic fitting, and progressive gait training.',
        'below knee amputation,above knee amputation,BKA,AKA,transtibial,transfemoral,'
        'leg,prosthetic leg,limb loss,gait',
    ),
    (
        'Amputations & Limb Loss',
        'Upper Limb Amputation',
        'After arm or hand amputation, therapy addresses desensitisation, prosthetic '
        'training, and functional independence with one-handed techniques.',
        'arm amputation,hand amputation,below elbow,above elbow,prosthetic arm,BEA,AEA',
    ),
    # --- Chronic Pain ---
    (
        'Chronic Pain',
        'Chronic Low Back Pain',
        'Persistent low back pain lasting more than 12 weeks is best managed with active '
        'physiotherapy, education, and graded exercise.',
        'back pain,lower back,lumbar,sciatica,chronic back,disc,LBP,spine',
    ),
    (
        'Chronic Pain',
        'Fibromyalgia',
        'Fibromyalgia causes widespread musculoskeletal pain and fatigue. '
        'Graded activity, pain neuroscience education, and hydrotherapy are used.',
        'fibromyalgia,widespread pain,fatigue,tender points,chronic pain,FMS',
    ),
    (
        'Chronic Pain',
        'Complex Regional Pain Syndrome',
        'CRPS causes severe, disproportionate pain after injury or surgery. '
        'Specialist physiotherapy uses graded motor imagery and desensitisation.',
        'CRPS,complex regional pain syndrome,RSD,burning pain,allodynia,nerve pain',
    ),
    # --- Neurological ---
    (
        'Neurological Conditions',
        'Stroke Rehabilitation',
        'Physiotherapy after stroke focuses on relearning movement, improving balance, '
        'and maximising independence in daily activities.',
        'stroke,CVA,cerebrovascular accident,hemiplegia,hemiparesis,paralysis,brain,neuro',
    ),
    (
        'Neurological Conditions',
        'Parkinson\'s Disease',
        'Exercise and physiotherapy slow functional decline in Parkinson\'s, '
        'addressing gait, balance, freezing, and posture.',
        'parkinsons,parkinson disease,PD,tremor,rigidity,bradykinesia,gait,balance,neuro',
    ),
    (
        'Neurological Conditions',
        'Spinal Cord Injury',
        'After SCI, physiotherapy aims to maximise function at every level of injury, '
        'from mobility to respiratory management.',
        'spinal cord injury,SCI,paraplegia,quadriplegia,tetraplegia,wheelchair,paralysis',
    ),
    (
        'Neurological Conditions',
        'Traumatic Brain Injury',
        'TBI rehabilitation addresses cognition, balance, spasticity, and functional mobility '
        'using an interdisciplinary approach.',
        'TBI,traumatic brain injury,brain injury,head injury,concussion,acquired brain',
    ),
    # --- Cardiac ---
    (
        'Cardiac Conditions',
        'Post-Heart Attack Rehabilitation',
        'Cardiac rehab after a heart attack uses supervised exercise and education '
        'to reduce the risk of future events and restore confidence.',
        'heart attack,myocardial infarction,MI,STEMI,NSTEMI,cardiac rehab,coronary',
    ),
    (
        'Cardiac Conditions',
        'Post-Cardiac Surgery',
        'Following bypass, valve, or heart transplant surgery, '
        'physiotherapy restores exercise capacity and breathing function.',
        'heart surgery,bypass,CABG,valve surgery,cardiac surgery,open heart,post-op cardiac',
    ),
    (
        'Cardiac Conditions',
        'Heart Failure Management',
        'Exercise-based cardiac rehab for heart failure improves symptoms, '
        'exercise tolerance, and quality of life.',
        'heart failure,CHF,congestive heart failure,reduced ejection fraction,HFrEF',
    ),
    # --- Pulmonary ---
    (
        'Pulmonary Conditions',
        'COPD Rehabilitation',
        'Pulmonary rehab for COPD combines exercise training, breathing techniques, '
        'and education to reduce breathlessness and hospitalisations.',
        'COPD,chronic obstructive pulmonary disease,emphysema,chronic bronchitis,breathing,SOB',
    ),
    (
        'Pulmonary Conditions',
        'Asthma Management',
        'Physiotherapy for asthma includes breathing pattern retraining, '
        'airway clearance, and exercise prescription.',
        'asthma,wheeze,breathlessness,breathing retraining,airways,respiratory',
    ),
    (
        'Pulmonary Conditions',
        'Post-COVID Respiratory Rehab',
        'Long COVID and post-COVID recovery programs address breathlessness, '
        'fatigue, and deconditioning with graded exercise.',
        'covid,long covid,post covid,COVID-19,breathlessness,fatigue,recovery,respiratory',
    ),
    # --- Geriatric ---
    (
        'Geriatric Conditions',
        'Falls Prevention',
        'Our falls prevention program strengthens balance, coordination, and lower '
        'limb strength to reduce the risk of falling in older adults.',
        'falls,fall prevention,balance,elderly,seniors,geriatric,older adults,trip',
    ),
    (
        'Geriatric Conditions',
        'Functional Decline',
        'Deconditioning and functional decline after hospitalisation or illness '
        'are reversed through progressive exercise and mobility training.',
        'functional decline,deconditioning,weakness,frailty,mobility,hospital,elderly',
    ),
    (
        'Geriatric Conditions',
        'Osteoporosis Management',
        'Weight-bearing and resistance exercise programs improve bone density '
        'and reduce fracture risk in people with osteoporosis.',
        'osteoporosis,bone density,brittle bones,fracture risk,osteopenia,DEXA',
    ),
    # --- Oncology ---
    (
        'Oncology Rehabilitation',
        'Cancer-Related Fatigue',
        'Graded exercise therapy is the most effective treatment for cancer-related '
        'fatigue during and after chemotherapy or radiation.',
        'cancer fatigue,chemo fatigue,cancer,oncology,tiredness,energy,CRF',
    ),
    (
        'Oncology Rehabilitation',
        'Lymphoedema Management',
        'Complete decongestive therapy (CDT) reduces limb swelling caused by '
        'lymph node removal or damage during cancer treatment.',
        'lymphoedema,lymphedema,swelling,breast cancer,arm swelling,leg swelling,CDT',
    ),
    # --- Post-Surgical ---
    (
        'Post-Surgical Rehabilitation',
        'Total Knee Replacement',
        'Following TKR, physiotherapy restores range of motion, strength, '
        'and walking ability through a structured 12-week program.',
        'knee replacement,TKR,total knee replacement,arthroplasty,post-op knee,knee surgery',
    ),
    (
        'Post-Surgical Rehabilitation',
        'Total Hip Replacement',
        'Hip replacement rehab focuses on safe mobilisation, strength, '
        'and returning to full daily activities.',
        'hip replacement,THR,total hip replacement,arthroplasty,post-op hip,hip surgery',
    ),
    (
        'Post-Surgical Rehabilitation',
        'Spinal Fusion Recovery',
        'After spinal fusion surgery, physiotherapy restores core stability, '
        'posture, and safe functional movement.',
        'spinal fusion,spinal surgery,discectomy,laminectomy,ALIF,TLIF,back surgery,post-op spine',
    ),
]

# Each entry: (name, title, bio, condition_names list)
PHYSIOS = [
    (
        'Dr. Sarah Chen',
        'Senior Physiotherapist',
        'Dr. Chen holds a PhD in Sports Rehabilitation and has over 12 years of experience '
        'working with elite athletes and active individuals. She specialises in ACL reconstruction '
        'recovery, shoulder injuries, and return-to-sport programs.',
        ['ACL Injury', 'Rotator Cuff Tear', 'Ankle Sprain'],
    ),
    (
        'James Tan',
        'Principal Physiotherapist',
        'James is a neurological physiotherapy specialist with 15 years of experience '
        'in stroke rehabilitation and Parkinson\'s disease management. He trained at the '
        'National Neuroscience Institute.',
        ['Stroke Rehabilitation', 'Parkinson\'s Disease', 'Traumatic Brain Injury'],
    ),
    (
        'Dr. Emily Wong',
        'Consultant Physiotherapist',
        'Dr. Wong completed advanced training in cardiopulmonary rehabilitation at the '
        'Royal Brompton Hospital. She runs our cardiac and pulmonary rehab programs and '
        'has a special interest in post-COVID recovery.',
        ['Post-Heart Attack Rehabilitation', 'Post-Cardiac Surgery', 'COPD Rehabilitation',
         'Post-COVID Respiratory Rehab'],
    ),
    (
        'Michael Lee',
        'Senior Physiotherapist',
        'Michael has extensive experience in post-surgical rehabilitation following joint '
        'replacement and spinal procedures. He uses evidence-based progressive loading '
        'protocols to optimise surgical outcomes.',
        ['Total Knee Replacement', 'Total Hip Replacement', 'Spinal Fusion Recovery',
         'Knee Osteoarthritis'],
    ),
    (
        'Dr. Priya Sharma',
        'Principal Physiotherapist',
        'Dr. Sharma is our geriatric and chronic pain specialist. She has published '
        'research on falls prevention and manages our community-based older adult programs. '
        'She is certified in pain neuroscience education.',
        ['Falls Prevention', 'Functional Decline', 'Osteoporosis Management',
         'Chronic Low Back Pain', 'Fibromyalgia'],
    ),
    (
        'David Ng',
        'Certified Hand Therapist',
        'David is a certified hand therapist (CHT) with specialist training in upper limb '
        'conditions and microsurgery rehabilitation. He manages complex hand injuries, '
        'nerve injuries, and post-surgical upper limb cases.',
        ['Carpal Tunnel Syndrome', 'Tennis Elbow', 'Trigger Finger',
         'De Quervain\'s Tenosynovitis'],
    ),
    (
        'Dr. Rachel Lim',
        'Senior Physiotherapist',
        'Dr. Lim specialises in oncology rehabilitation and lymphoedema management. '
        'She is trained in complete decongestive therapy (CDT) and works closely with '
        'the oncology team to support patients through and after cancer treatment.',
        ['Cancer-Related Fatigue', 'Lymphoedema Management', 'Complex Regional Pain Syndrome'],
    ),
    (
        'Andrew Koh',
        'Physiotherapist',
        'Andrew specialises in amputee rehabilitation and prosthetic training. '
        'He has completed advanced training in residual limb management and works '
        'with both upper and lower limb amputees to achieve their mobility goals.',
        ['Lower Limb Amputation', 'Upper Limb Amputation', 'Spinal Cord Injury'],
    ),
]


class Command(BaseCommand):
    help = 'Seed the database with initial physiotherapy service data.'

    def handle(self, *args, **options):
        self.stdout.write('Seeding display groups...')
        groups = {}
        for g in DISPLAY_GROUPS:
            obj, _ = DisplayGroup.objects.get_or_create(
                name=g['name'], defaults={'icon': g['icon'], 'order': g['order']}
            )
            groups[g['name']] = obj

        self.stdout.write('Seeding service categories...')
        categories = {}
        for group_name, cat_name, desc, order, image_url in SERVICE_CATEGORIES:
            obj, _ = ServiceCategory.objects.get_or_create(
                name=cat_name,
                defaults={
                    'display_group': groups[group_name],
                    'description': desc,
                    'order': order,
                    'image_url': image_url,
                },
            )
            # Update image_url on existing records too
            if obj.image_url != image_url:
                obj.image_url = image_url
                obj.save(update_fields=['image_url'])
            categories[cat_name] = obj

        self.stdout.write('Seeding conditions...')
        conditions = {}
        for cat_name, cond_name, summary, keywords in CONDITIONS:
            obj, _ = Condition.objects.get_or_create(
                name=cond_name,
                defaults={
                    'service_category': categories[cat_name],
                    'summary': summary,
                    'search_keywords': keywords,
                },
            )
            conditions[cond_name] = obj

        self.stdout.write('Seeding physios...')
        for name, title, bio, cond_names in PHYSIOS:
            physio, _ = Physio.objects.get_or_create(
                name=name, defaults={'title': title, 'bio': bio}
            )
            linked = [conditions[cn] for cn in cond_names if cn in conditions]
            physio.conditions.set(linked)

        self.stdout.write('Seeding condition images...')
        for cond_name, img_url in CONDITION_IMAGES.items():
            if cond_name in conditions:
                obj = conditions[cond_name]
                if obj.image_url != img_url:
                    obj.image_url = img_url
                    obj.save(update_fields=['image_url'])

        self.stdout.write('Seeding videos...')
        for cond_name, yt_id, caption in VIDEOS:
            if cond_name in conditions:
                ConditionMedia.objects.get_or_create(
                    condition=conditions[cond_name],
                    youtube_id=yt_id,
                    defaults={'media_type': ConditionMedia.YOUTUBE, 'caption': caption},
                )

        self.stdout.write('Seeding placeholder images...')
        for cond_name, img_url, caption in IMAGES:
            if cond_name in conditions:
                ConditionMedia.objects.get_or_create(
                    condition=conditions[cond_name],
                    caption=caption,
                    defaults={
                        'media_type': ConditionMedia.IMAGE,
                        'image_url': img_url,
                    },
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'Done. '
                f'{DisplayGroup.objects.count()} groups, '
                f'{ServiceCategory.objects.count()} categories, '
                f'{Condition.objects.count()} conditions, '
                f'{Physio.objects.count()} physios, '
                f'{ConditionMedia.objects.count()} media items.'
            )
        )
