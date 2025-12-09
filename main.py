"""
Simple Streamlit UI for Content Generation System
Connects to the FastAPI backend at http://localhost:9000
"""
import streamlit as st
import requests
import json
from typing import Dict, Any, Optional, List
import time

# Curriculum Data Structure
CURRICULUM_DATA = {
    "Grade 10": {
        "Mathematics": {
            "Real Numbers": [
                "Introduction",
                "The Fundamental Theorem of Arithmetic",
                "Revisiting Irrational Numbers",
                "Summary"
            ],
            "Polynomials": [
                "Introduction",
                "Geometrical Meaning of the Zeroes of a Polynomial",
                "Relationship between Zeroes and Coefficients of a Polynomial",
                "Summary"
            ],
            "Pair of Linear Equations in Two Variables": [
                "Introduction",
                "Graphical Method of Solution of a Pair of Linear Equations",
                "Algebraic Methods of Solving a Pair of Linear Equations",
                "Substitution Method",
                "Elimination Method",
                "Summary"
            ],
            "Quadratic Equations": [
                "Introduction",
                "Quadratic Equations",
                "Solution of a Quadratic Equation by Factorisation",
                "Nature of Roots",
                "Summary"
            ],
            "Arithmetic Progressions": [
                "Introduction",
                "Arithmetic Progressions",
                "nth Term of an AP",
                "Sum of First n Terms of an AP",
                "Summary"
            ],
            "Triangles": [
                "Introduction",
                "Similar Figures",
                "Similarity of Triangles",
                "Criteria for Similarity of Triangles",
                "Summary"
            ],
            "Coordinate Geometry": [
                "Introduction",
                "Distance Formula",
                "Section Formula",
                "Summary"
            ],
            "Introduction to Trigonometry": [
                "Introduction",
                "Trigonometric Ratios",
                "Trigonometric Ratios of Some Specific Angles",
                "Trigonometric Identities",
                "Summary"
            ],
            "Some Applications of Trigonometry": [
                "Heights and Distances",
                "Summary"
            ],
            "Circles": [
                "Introduction",
                "Tangent to a Circle",
                "Number of Tangents from a Point on a Circle",
                "Summary"
            ],
            "Areas Related to Circles": [
                "Areas of Sector and Segment of a Circle",
                "Summary"
            ],
            "Surface Areas and Volumes": [
                "Introduction",
                "Surface Area of a Combination of Solids",
                "Volume of a Combination of Solids",
                "Summary"
            ],
            "Statistics": [
                "Introduction",
                "Mean of Grouped Data",
                "Mode of Grouped Data",
                "Median of Grouped Data",
                "Summary"
            ],
            "Probability": [
                "Probability — A Theoretical Approach",
                "Summary"
            ]
        },
        "Science": {
            "Chemical Reactions and Equations": [
                "Introduction",
                "Chemical Equations",
                "Types of Chemical Reactions",
                "Oxidation and Reduction",
                "Summary"
            ],
            "Acids, Bases and Salts": [
                "Introduction",
                "Understanding the Chemical Properties of Acids and Bases",
                "What do all Acids and Bases have in Common",
                "How Strong are Acid or Base Solutions",
                "More about Salts",
                "Summary"
            ],
            "Metals and Non-metals": [
                "Introduction",
                "Physical Properties",
                "Chemical Properties of Metals",
                "How do Metals and Non-metals React",
                "Occurrence of Metals",
                "Corrosion",
                "Summary"
            ],
            "Carbon and its Compounds": [
                "Introduction",
                "Bonding in Carbon - The Covalent Bond",
                "Versatile Nature of Carbon",
                "Chemical Properties of Carbon Compounds",
                "Some Important Carbon Compounds",
                "Soaps and Detergents",
                "Summary"
            ],
            "Life Processes": [
                "Introduction",
                "Nutrition",
                "Respiration",
                "Transportation",
                "Excretion",
                "Summary"
            ],
            "Control and Coordination": [
                "Introduction",
                "Animals - Nervous System",
                "Coordination in Plants",
                "Hormones in Animals",
                "Summary"
            ],
            "How do Organisms Reproduce": [
                "Introduction",
                "Do Organisms Create Exact Copies of Themselves",
                "Modes of Reproduction used by Single Organisms",
                "Sexual Reproduction",
                "Summary"
            ],
            "Heredity and Evolution": [
                "Introduction",
                "Accumulation of Variation during Reproduction",
                "Heredity",
                "Evolution",
                "Summary"
            ],
            "Light - Reflection and Refraction": [
                "Introduction",
                "Reflection of Light",
                "Spherical Mirrors",
                "Refraction of Light",
                "Summary"
            ],
            "The Human Eye and the Colourful World": [
                "Introduction",
                "The Human Eye",
                "Defects of Vision and their Correction",
                "Refraction of Light through a Prism",
                "Atmospheric Refraction",
                "Scattering of Light",
                "Summary"
            ],
            "Electricity": [
                "Introduction",
                "Electric Current and Circuit",
                "Electric Potential and Potential Difference",
                "Circuit Diagram",
                "Ohm's Law",
                "Factors on which the Resistance of a Conductor Depends",
                "Resistance of a System of Resistors",
                "Heating Effect of Electric Current",
                "Electric Power",
                "Summary"
            ],
            "Magnetic Effects of Electric Current": [
                "Introduction",
                "Magnetic Field and Field Lines",
                "Magnetic Field due to a Current-carrying Conductor",
                "Force on a Current-carrying Conductor in a Magnetic Field",
                "Electric Motor",
                "Electromagnetic Induction",
                "Electric Generator",
                "Domestic Electric Circuits",
                "Summary"
            ],
            "Sources of Energy": [
                "Introduction",
                "Conventional Sources of Energy",
                "Alternative or Non-conventional Sources of Energy",
                "Environmental Consequences",
                "Summary"
            ],
            "Our Environment": [
                "Introduction",
                "Ecosystem - What are its Components",
                "How do our Activities affect the Environment",
                "Summary"
            ],
            "Sustainable Management of Natural Resources": [
                "Introduction",
                "Why do we need to Manage our Resources",
                "Forests and Wildlife",
                "Water for All",
                "Coal and Petroleum",
                "Summary"
            ]
        },
        "Physics": {
            "Light - Reflection and Refraction": [
                "Introduction",
                "Reflection of Light",
                "Spherical Mirrors",
                "Refraction of Light",
                "Laws of Refraction",
                "Refractive Index",
                "Refraction by Spherical Lenses",
                "Image Formation by Lenses",
                "Lens Formula and Magnification",
                "Power of a Lens",
                "Summary"
            ],
            "The Human Eye and the Colourful World": [
                "Introduction",
                "The Human Eye",
                "Defects of Vision and their Correction",
                "Refraction of Light through a Prism",
                "Dispersion of White Light by a Glass Prism",
                "Atmospheric Refraction",
                "Scattering of Light",
                "Summary"
            ],
            "Electricity": [
                "Introduction",
                "Electric Current and Circuit",
                "Electric Potential and Potential Difference",
                "Circuit Diagram",
                "Ohm's Law",
                "Factors on which the Resistance of a Conductor Depends",
                "Resistance of a System of Resistors",
                "Heating Effect of Electric Current",
                "Electric Power",
                "Summary"
            ],
            "Magnetic Effects of Electric Current": [
                "Introduction",
                "Magnetic Field and Field Lines",
                "Magnetic Field due to a Current-carrying Conductor",
                "Force on a Current-carrying Conductor in a Magnetic Field",
                "Electric Motor",
                "Electromagnetic Induction",
                "Electric Generator",
                "Domestic Electric Circuits",
                "Summary"
            ],
            "Sources of Energy": [
                "Introduction",
                "What is a Good Source of Energy",
                "Conventional Sources of Energy",
                "Alternative or Non-conventional Sources of Energy",
                "Environmental Consequences",
                "Summary"
            ]
        },
        "Chemistry": {
            "Chemical Reactions and Equations": [
                "Introduction",
                "Chemical Equations",
                "Types of Chemical Reactions",
                "Oxidation and Reduction",
                "Summary"
            ],
            "Acids, Bases and Salts": [
                "Introduction",
                "Understanding the Chemical Properties of Acids and Bases",
                "What do all Acids and Bases have in Common",
                "How Strong are Acid or Base Solutions",
                "More about Salts",
                "Summary"
            ],
            "Metals and Non-metals": [
                "Introduction",
                "Physical Properties",
                "Chemical Properties of Metals",
                "How do Metals and Non-metals React",
                "Occurrence of Metals",
                "Corrosion",
                "Summary"
            ],
            "Carbon and its Compounds": [
                "Introduction",
                "Bonding in Carbon - The Covalent Bond",
                "Versatile Nature of Carbon",
                "Chemical Properties of Carbon Compounds",
                "Some Important Carbon Compounds",
                "Soaps and Detergents",
                "Summary"
            ],
            "Periodic Classification of Elements": [
                "Introduction",
                "Early Attempts at the Classification of Elements",
                "Mendeleev's Periodic Table",
                "The Modern Periodic Table",
                "Trends in Modern Periodic Table",
                "Summary"
            ]
        }
    },
    "Grade 9": {
        "Mathematics": {
            "Number Systems": [
                "Introduction",
                "Irrational Numbers",
                "Real Numbers and their Decimal Expansions",
                "Representing Real Numbers on the Number Line",
                "Operations on Real Numbers",
                "Laws of Exponents for Real Numbers",
                "Summary"
            ],
            "Polynomials": [
                "Introduction",
                "Polynomials in One Variable",
                "Zeroes of a Polynomial",
                "Remainder Theorem",
                "Factorisation of Polynomials",
                "Algebraic Identities",
                "Summary"
            ],
            "Coordinate Geometry": [
                "Introduction",
                "Cartesian System",
                "Plotting a Point in the Plane if its Coordinates are given",
                "Summary"
            ],
            "Linear Equations in Two Variables": [
                "Introduction",
                "Linear Equations",
                "Solution of a Linear Equation",
                "Graph of a Linear Equation in Two Variables",
                "Equations of Lines Parallel to x-axis and y-axis",
                "Summary"
            ],
            "Introduction to Euclid's Geometry": [
                "Introduction",
                "Euclid's Definitions, Axioms and Postulates",
                "Equivalent Versions of Euclid's Fifth Postulate",
                "Summary"
            ],
            "Lines and Angles": [
                "Introduction",
                "Basic Terms and Definitions",
                "Intersecting Lines and Non-intersecting Lines",
                "Pairs of Angles",
                "Parallel Lines and a Transversal",
                "Lines Parallel to the Same Line",
                "Angle Sum Property of a Triangle",
                "Summary"
            ],
            "Triangles": [
                "Introduction",
                "Congruence of Triangles",
                "Criteria for Congruence of Triangles",
                "Some Properties of a Triangle",
                "Some More Criteria for Congruence of Triangles",
                "Inequalities in a Triangle",
                "Summary"
            ],
            "Quadrilaterals": [
                "Introduction",
                "Angle Sum Property of a Quadrilateral",
                "Types of Quadrilaterals",
                "Properties of a Parallelogram",
                "Another Condition for a Quadrilateral to be a Parallelogram",
                "The Mid-point Theorem",
                "Summary"
            ],
            "Areas of Parallelograms and Triangles": [
                "Introduction",
                "Figures on the Same Base and Between the Same Parallels",
                "Parallelograms on the Same Base and Between the Same Parallels",
                "Triangles on the Same Base and Between the Same Parallels",
                "Summary"
            ],
            "Circles": [
                "Introduction",
                "Circles and its Related Terms: A Review",
                "Angle Subtended by a Chord at a Point",
                "Perpendicular from the Centre to a Chord",
                "Circle through Three Points",
                "Equal Chords and their Distances from the Centre",
                "Angle Subtended by an Arc of a Circle",
                "Cyclic Quadrilaterals",
                "Summary"
            ],
            "Constructions": [
                "Introduction",
                "Basic Constructions",
                "Some Constructions of Triangles",
                "Summary"
            ],
            "Heron's Formula": [
                "Introduction",
                "Area of a Triangle — by Heron's Formula",
                "Application of Heron's Formula in Finding Areas of Quadrilaterals",
                "Summary"
            ],
            "Surface Areas and Volumes": [
                "Introduction",
                "Surface Area of a Cuboid and a Cube",
                "Surface Area of a Right Circular Cylinder",
                "Surface Area of a Right Circular Cone",
                "Surface Area of a Sphere",
                "Volume of a Cuboid",
                "Volume of a Cylinder",
                "Volume of a Right Circular Cone",
                "Volume of a Sphere",
                "Summary"
            ],
            "Statistics": [
                "Introduction",
                "Collection of Data",
                "Presentation of Data",
                "Graphical Representation of Data",
                "Measures of Central Tendency",
                "Summary"
            ],
            "Probability": [
                "Introduction",
                "Probability — A Theoretical Approach",
                "Summary"
            ]
        },
        "Science": {
            "Matter in Our Surroundings": [
                "Introduction",
                "Physical Nature of Matter",
                "Characteristics of Particles of Matter",
                "States of Matter",
                "Can Matter Change its State",
                "Evaporation",
                "Summary"
            ],
            "Is Matter Around Us Pure": [
                "Introduction",
                "What is a Mixture",
                "What is a Solution",
                "Separating the Components of a Mixture",
                "Physical and Chemical Changes",
                "What are the Types of Pure Substances",
                "Summary"
            ],
            "Atoms and Molecules": [
                "Introduction",
                "Laws of Chemical Combination",
                "What is an Atom",
                "What is a Molecule",
                "Writing Chemical Formulae",
                "Molecular Mass and Mole Concept",
                "Summary"
            ],
            "Structure of the Atom": [
                "Introduction",
                "Charged Particles in Matter",
                "The Structure of an Atom",
                "How are Electrons Distributed in Different Orbits (Shells)",
                "Valency",
                "Atomic Number and Mass Number",
                "Summary"
            ],
            "The Fundamental Unit of Life": [
                "Introduction",
                "What are Living Organisms Made Up of",
                "What is a Cell Made Up of",
                "What is the Structural Organisation of a Cell",
                "Summary"
            ],
            "Tissues": [
                "Introduction",
                "Are Plants and Animals Made of Same Types of Tissues",
                "Plant Tissues",
                "Animal Tissues",
                "Summary"
            ],
            "Diversity in Living Organisms": [
                "Introduction",
                "What is the Basis of Classification",
                "Classification and Evolution",
                "The Hierarchy of Classification Groups",
                "Plantae",
                "Animalia",
                "Summary"
            ],
            "Motion": [
                "Introduction",
                "Describing Motion",
                "Measuring the Rate of Motion",
                "Rate of Change of Velocity",
                "Graphical Representation of Motion",
                "Equations of Motion by Graphical Method",
                "Uniform Circular Motion",
                "Summary"
            ],
            "Force and Laws of Motion": [
                "Introduction",
                "Balanced and Unbalanced Forces",
                "First Law of Motion",
                "Inertia and Mass",
                "Second Law of Motion",
                "Third Law of Motion",
                "Conservation of Momentum",
                "Summary"
            ],
            "Gravitation": [
                "Introduction",
                "Gravitation",
                "Free Fall",
                "Mass",
                "Weight",
                "Thrust and Pressure",
                "Archimedes' Principle",
                "Relative Density",
                "Summary"
            ],
            "Work and Energy": [
                "Introduction",
                "Work",
                "Energy",
                "Rate of Doing Work",
                "Summary"
            ],
            "Sound": [
                "Introduction",
                "Production of Sound",
                "Propagation of Sound",
                "Reflection of Sound",
                "Echo",
                "Reverberation",
                "Uses of Multiple Reflection of Sound",
                "Range of Hearing",
                "Applications of Ultrasound",
                "Structure of Human Ear",
                "Summary"
            ],
            "Why Do We Fall Ill": [
                "Introduction",
                "Health and its Failure",
                "Disease and its Causes",
                "Infectious Diseases",
                "Summary"
            ],
            "Natural Resources": [
                "Introduction",
                "The Breath of Life: Air",
                "Water: A Wonder Liquid",
                "Mineral Riches in the Soil",
                "Biogeochemical Cycles",
                "Ozone Layer",
                "Summary"
            ],
            "Improvement in Food Resources": [
                "Introduction",
                "Improvement in Crop Yields",
                "Animal Husbandry",
                "Summary"
            ]
        },
        "Physics": {
            "Motion": [
                "Introduction",
                "Describing Motion",
                "Measuring the Rate of Motion",
                "Rate of Change of Velocity",
                "Graphical Representation of Motion",
                "Equations of Motion by Graphical Method",
                "Uniform Circular Motion",
                "Summary"
            ],
            "Force and Laws of Motion": [
                "Introduction",
                "Balanced and Unbalanced Forces",
                "First Law of Motion",
                "Inertia and Mass",
                "Second Law of Motion",
                "Third Law of Motion",
                "Conservation of Momentum",
                "Summary"
            ],
            "Gravitation": [
                "Introduction",
                "Gravitation",
                "Free Fall",
                "Mass",
                "Weight",
                "Thrust and Pressure",
                "Archimedes' Principle",
                "Relative Density",
                "Summary"
            ],
            "Work and Energy": [
                "Introduction",
                "Work",
                "Energy",
                "Rate of Doing Work",
                "Summary"
            ],
            "Sound": [
                "Introduction",
                "Production of Sound",
                "Propagation of Sound",
                "Reflection of Sound",
                "Echo",
                "Reverberation",
                "Uses of Multiple Reflection of Sound",
                "Range of Hearing",
                "Applications of Ultrasound",
                "Structure of Human Ear",
                "Summary"
            ]
        },
        "Chemistry": {
            "Matter in Our Surroundings": [
                "Introduction",
                "Physical Nature of Matter",
                "Characteristics of Particles of Matter",
                "States of Matter",
                "Can Matter Change its State",
                "Evaporation",
                "Summary"
            ],
            "Is Matter Around Us Pure": [
                "Introduction",
                "What is a Mixture",
                "What is a Solution",
                "Separating the Components of a Mixture",
                "Physical and Chemical Changes",
                "What are the Types of Pure Substances",
                "Summary"
            ],
            "Atoms and Molecules": [
                "Introduction",
                "Laws of Chemical Combination",
                "What is an Atom",
                "What is a Molecule",
                "Writing Chemical Formulae",
                "Molecular Mass and Mole Concept",
                "Summary"
            ],
            "Structure of the Atom": [
                "Introduction",
                "Charged Particles in Matter",
                "The Structure of an Atom",
                "How are Electrons Distributed in Different Orbits (Shells)",
                "Valency",
                "Atomic Number and Mass Number",
                "Summary"
            ]
        }
    }
}

def get_chapters(grade: str, subject: str) -> List[str]:
    """Get list of chapters for a given grade and subject"""
    if grade in CURRICULUM_DATA and subject in CURRICULUM_DATA[grade]:
        return list(CURRICULUM_DATA[grade][subject].keys())
    return []

def get_topics(grade: str, subject: str, chapter: str) -> List[str]:
    """Get list of topics for a given grade, subject, and chapter"""
    if grade in CURRICULUM_DATA and subject in CURRICULUM_DATA[grade]:
        if chapter in CURRICULUM_DATA[grade][subject]:
            return CURRICULUM_DATA[grade][subject][chapter]
    return []

# API Configuration
# Read API base URL and health URL from Streamlit secrets
try:
    # type: ignore - st.secrets is a dynamic object that pyright doesn't understand
    api_secrets = st.secrets["api"]  # type: ignore
    API_BASE_URL = str(api_secrets["base_url"])  # type: ignore
    HEALTH_ENDPOINT = str(api_secrets["health_url"])  # type: ignore
except (KeyError, AttributeError, TypeError):
    st.error("""
    ⚠️ **API Configuration Missing**
    
    Please configure the API URLs in your secrets:
    1. For local development: Create `.streamlit/secrets.toml` with:
       ```toml
       [api]
       base_url = "https://devagentguard.vigilnz.com/agent"
       health_url = "https://devagentguard.vigilnz.com/health"
       ```
    2. For production: Add the secret in your Streamlit Cloud app settings.
    """)
    st.stop()

API_ENDPOINT = f"{API_BASE_URL}/api/v1/content/generate"
UPLOAD_ENDPOINT = f"{API_BASE_URL}/api/v1/content/upload"
UPLOADS_LIST_ENDPOINT = f"{API_BASE_URL}/api/v1/content/uploads"
AGENTS_ENDPOINT = f"{API_BASE_URL}/api/v1/agents/"

# Page Configuration
st.set_page_config(
    page_title="Content Generation System",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

def check_api_health() -> bool:
    """Check if the API is running"""
    try:
        response = requests.get(HEALTH_ENDPOINT, timeout=30)
        # print(f"Response:\n {response}")
        return response.status_code == 200
    except:
        return False

def get_available_agents() -> list:
    """Get list of available agents"""
    try:
        response = requests.get(AGENTS_ENDPOINT, timeout=200)
        if response.status_code == 200:
            return response.json().get("agents", [])
    except:
        pass
    return []

def generate_content(request_data: Dict[str, Any]) -> Dict[str, Any]:
    """Call the API to generate content"""
    try:
        response = requests.post(
            API_ENDPOINT,
            json=request_data,
            timeout=600
            
        )
        
        # Handle validation errors (422)
        if response.status_code == 422:
            error_detail = response.json()
            validation_errors = error_detail.get("detail", [])
            error_messages = []
            for error in validation_errors:
                field = error.get("loc", [])[-1] if error.get("loc") else "unknown"
                msg = error.get("msg", "Validation error")
                error_messages.append(f"{field}: {msg}")
            return {
                "error": "Validation Error",
                "detail": "; ".join(error_messages),
                "full_error": error_detail,
                "status": "error",
                "status_code": 422
            }
        
        # Handle 400 Bad Request errors
        if response.status_code == 400:
            try:
                error_detail = response.json()
                return {
                    "error": error_detail.get("detail", "Bad Request"),
                    "detail": error_detail.get("detail", "Bad Request"),
                    "status": "error",
                    "status_code": 400
                }
            except:
                return {
                    "error": response.text or "Bad Request",
                    "detail": response.text or "Bad Request",
                    "status": "error",
                    "status_code": 400
                }
        
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        # Handle HTTP errors with more detail
        error_detail = {"error": str(e), "status": "error"}
        if e.response is not None:
            try:
                error_json = e.response.json()
                error_detail["detail"] = error_json.get("detail", str(e))
                error_detail["status_code"] = e.response.status_code
            except:
                error_detail["detail"] = e.response.text if hasattr(e.response, 'text') else str(e)
                error_detail["status_code"] = e.response.status_code
        return error_detail
    except requests.exceptions.RequestException as e:
        return {"error": str(e), "status": "error"}

def stop_current_generation() -> Dict[str, Any]:
    """Stop the current/latest active generation"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/v1/content/generate/stop",
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e), "status": "error"}

def stop_workflow(workflow_id: str) -> Dict[str, Any]:
    """Stop a running workflow by workflow_id"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/v1/content/workflow/{workflow_id}/stop",
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e), "status": "error"}

def list_active_workflows() -> Dict[str, Any]:
    """List all active workflows"""
    try:
        response = requests.get(
            f"{API_BASE_URL}/api/v1/content/workflows",
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e), "workflows": []}

def upload_file(file_data, filename: str) -> Dict[str, Any]:
    """Upload file to the API"""
    try:
        files = {"file": (filename, file_data, "application/octet-stream")}
        response = requests.post(
            UPLOAD_ENDPOINT,
            files=files,
            timeout=600
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e), "status": "error"}

def list_uploads() -> Dict[str, Any]:
    """Get list of uploaded files"""
    try:
        response = requests.get(UPLOADS_LIST_ENDPOINT, timeout=200)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e), "uploads": []}

def main():
    """Main Streamlit application"""
    
    # Title and Header
    st.title("📚 Educational Content Generation System")
    st.markdown("Generate high-quality educational content using AI agents")
    st.markdown("---")
    
    # Check API Health (with caching to reduce API calls)
    # Cache health check result for 5 seconds to avoid excessive API calls
    current_time = time.time()
    health_cache_key = 'api_health_check'
    health_cache_time_key = 'api_health_check_time'
    cache_duration = 5  # seconds
    
    # Check if we have a cached result that's still valid
    if (health_cache_key in st.session_state and 
        health_cache_time_key in st.session_state and
        current_time - st.session_state[health_cache_time_key] < cache_duration):
        api_healthy = st.session_state[health_cache_key]
    else:
        # Perform health check and cache result
        api_healthy = check_api_health()
        st.session_state[health_cache_key] = api_healthy
        st.session_state[health_cache_time_key] = current_time
    
    if not api_healthy:
        st.error("❌ **API Server is not running!**")
        st.info("""
        **Please start the API server first:**
        1. Run `python start.py` in a terminal, OR
        2. Run `start_all_agents_wt_simple.bat` to start all agents
        
        The API should be available at: `https://devagentguard.vigilnz.com`
        """)
        st.stop()
    else:
        st.success("✅ **API Server is running**")
    
    # Sidebar - Agent Status
    with st.sidebar:
        st.header("🤖 Agent Status")
        if st.button("🔄 Refresh Status"):
            agents = get_available_agents()
            if agents:
                for agent in agents:
                    status = "🟢 Online" if agent.get("online", False) else "🔴 Offline"
                    st.write(f"**{agent.get('name', 'Unknown')}**: {status}")
            else:
                st.info("No agents discovered yet")
        
        st.markdown("---")
        st.markdown("### 📖 Quick Links")
        st.markdown(f"- [API Docs]({API_BASE_URL}/docs)")
        st.markdown(f"- [Health Check]({API_BASE_URL}/health)")
        st.markdown(f"- [Agent Cards]({API_BASE_URL}/.well-known/agent.json)")
    
    # Tabs for different features
    tab_gen, tab_upload, tab_memory = st.tabs(["📝 Generate Content", "📤 Upload Resources", "💬 Chat & Edit Content"])
    
    # Tab 1: Content Generation
    with tab_gen:
        st.header("📝 Content Generation Form")
        
        # Show active workflows section at the top for easy access
        with st.expander("🔄 Active Workflows & Stop Generation", expanded=True):
            col_refresh, col_auto = st.columns([1, 3])
            with col_refresh:
                if st.button("🔄 Refresh Workflows", key="refresh_workflows"):
                    # Clear cache to force refresh
                    if 'workflows_cache_time' in st.session_state:
                        del st.session_state['workflows_cache_time']
                    st.rerun()
            
            # Cache workflows data for 3 seconds to reduce API calls
            workflows_cache_key = 'workflows_data'
            workflows_cache_time_key = 'workflows_cache_time'
            workflows_cache_duration = 3  # seconds
            
            # Check if we have a cached result that's still valid
            if (workflows_cache_key in st.session_state and 
                workflows_cache_time_key in st.session_state and
                current_time - st.session_state[workflows_cache_time_key] < workflows_cache_duration):
                workflows_data = st.session_state[workflows_cache_key]
            else:
                # Fetch workflows and cache result
                workflows_data = list_active_workflows()
                st.session_state[workflows_cache_key] = workflows_data
                st.session_state[workflows_cache_time_key] = current_time
            
            active_workflows = [w for w in workflows_data.get("workflows", []) if w.get("status") in ["running", "initialization", "cancelling"]]
            
            if active_workflows:
                st.info(f"Found {len(active_workflows)} active workflow(s)")
                for workflow in active_workflows:
                    workflow_id = workflow.get("workflow_id", "unknown")
                    status = workflow.get("status", "unknown")
                    current_step = workflow.get("current_step", "unknown")
                    
                    col1, col2, col3 = st.columns([2, 2, 1])
                    with col1:
                        st.code(workflow_id)
                    with col2:
                        st.write(f"**Status:** {status} | **Step:** {current_step}")
                    with col3:
                        if st.button("⏹️ Stop", key=f"stop_{workflow_id}", type="secondary"):
                            try:
                                stop_result = stop_workflow(workflow_id)
                                if stop_result.get("status") == "success":
                                    st.success(f"⏹️ Stop request sent for {workflow_id}")
                                    st.rerun()
                                else:
                                    st.error(f"Failed: {stop_result.get('message', 'Unknown error')}")
                            except Exception as e:
                                st.error(f"Error: {str(e)}")
                    st.markdown("---")
            else:
                st.info("No active workflows found")
        
        # Show current workflow if available
        if st.session_state.get('current_workflow_id'):
            workflow_id = st.session_state.get('current_workflow_id')
            st.markdown("---")
            col_workflow, col_stop = st.columns([3, 1])
            with col_workflow:
                st.info(f"📋 **Current Workflow:** `{workflow_id}`")
            with col_stop:
                if st.button("⏹️ Stop", type="secondary", use_container_width=True, key="stop_current_workflow"):
                    try:
                        stop_result = stop_workflow(workflow_id)
                        if stop_result.get("status") == "success":
                            st.success("⏹️ **Stop request sent!**")
                            st.session_state.current_workflow_id = None
                            st.rerun()
                        else:
                            st.error(f"Failed: {stop_result.get('message', 'Unknown error')}")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
            st.markdown("---")
        
        # Basic Information - OUTSIDE form for reactive updates
        st.subheader("📚 Basic Information")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            grade = st.selectbox(
                "Grade/Class:",
                [f"Grade {i}" for i in range(1, 13)],
                index=9,  # Default to Grade 10
                help="Select the target grade level",
                key="grade_select"
            )
        
        with col2:
            subject = st.selectbox(
                "Subject:",
                ["Mathematics", "Science", "Physics", "Chemistry", "Biology", 
                 "English", "History", "Geography", "Computer Science"],
                index=0,  # Default to Mathematics
                help="Select the subject",
                key="subject_select"
            )
        
        with col3:
            content_type = st.selectbox(
                "Content Type:",
                ["Teacher Notes", "Chapter"],
                index=0,  # Default to Teacher Notes
                help="Select the type of content to generate",
                key="content_type_select"
            )
        
        st.markdown("---")
        
        # Chapter and Topic Selection - OUTSIDE form for reactive updates (MULTI-SELECT)
        col4, col5 = st.columns(2)
        
        with col4:
            # Get available chapters for selected grade and subject
            available_chapters = get_chapters(grade, subject)
            
            if available_chapters:
                # Use multiselect for multiple chapter selection
                chapter_key = f"chapter_multiselect_{grade}_{subject}"
                selected_chapters = st.multiselect(
                    "Chapters (Select one or more):",
                    options=available_chapters,
                    help=f"Select one or more chapters from the curriculum ({len(available_chapters)} chapters available). You can select multiple chapters to generate content for all of them.",
                    key=chapter_key,
                    default=[available_chapters[0]] if available_chapters else []
                )
                # Set primary chapter (first selected or first available)
                chapter = selected_chapters[0] if selected_chapters else (available_chapters[0] if available_chapters else "")
            else:
                # Fallback to text input if no curriculum data available
                chapter = st.text_input(
                    "Chapter Name:",
                    placeholder="e.g., Number Systems, Algebra, Cell Biology",
                    help="Enter the chapter name (curriculum data not available for this combination)",
                    key=f"chapter_text_{grade}_{subject}"
                )
                selected_chapters = [chapter] if chapter else []
        
        with col5:
            # Initialize topics_list
            topics_list = []
            topic = ""
            
            # Get available topics for selected chapters (multi-select)
            if selected_chapters and available_chapters:
                # Collect all topics from all selected chapters
                all_available_topics = []
                topics_by_chapter = {}
                
                for selected_chapter in selected_chapters:
                    chapter_topics = get_topics(grade, subject, selected_chapter)
                    if chapter_topics:
                        # Prefix topics with chapter name for clarity
                        for topic_item in chapter_topics:
                            topic_label = f"{selected_chapter}: {topic_item}"
                            all_available_topics.append(topic_label)
                            topics_by_chapter[topic_label] = {
                                "chapter": selected_chapter,
                                "topic": topic_item
                            }
                
                if all_available_topics:
                    # Use multiselect for multiple topic selection
                    topic_key = f"topic_multiselect_{grade}_{subject}_{'_'.join(selected_chapters[:3])}"  # Limit key length
                    selected_topic_labels = st.multiselect(
                        "Topics (Optional - Select one or more):",
                        options=all_available_topics,
                        help="Select one or more topics (leave empty for full chapters). Topics are prefixed with their chapter name.",
                        key=topic_key
                    )
                    
                    # Extract topics from selected labels
                    selected_topics = []
                    for label in selected_topic_labels:
                        if label in topics_by_chapter:
                            selected_topics.append(topics_by_chapter[label]["topic"])
                    
                    # For backward compatibility, use first topic as primary topic
                    topic = selected_topics[0] if selected_topics else ""
                    # Store all selected topics
                    topics_list = selected_topics if selected_topics else []
                else:
                    topic = st.text_input(
                        "Topic (Optional):",
                        placeholder="e.g., Introduction to Real Numbers",
                        help="Enter a topic or leave empty for full chapter",
                        key=f"topic_text_{grade}_{subject}"
                    )
                    topics_list = [topic] if topic else []
            else:
                topic = st.text_input(
                    "Topic (Optional):",
                    placeholder="e.g., Introduction to Real Numbers",
                    help="Leave empty for full chapter, or enter a topic for topic-wise content",
                    key=f"topic_fallback_{grade}_{subject}"
                )
                topics_list = [topic] if topic else []
        
        st.markdown("---")
        
        # Form for additional options and submission
        with st.form("content_generation_form"):
            # Additional Options
            st.subheader("⚙️ Additional Options")
            col6, col7 = st.columns(2)
            
            with col6:
                prep_level = st.selectbox(
                    "Preparation Level:",
                    ["Basic", "Intermediate", "Advanced"],
                    index=1,  # Default to Intermediate
                    help="Select the difficulty level"
                )
            
            with col7:
                additional_requirements = st.text_area(
                    "Additional Requirements (Optional):",
                    placeholder="e.g., Include visual examples, focus on problem-solving",
                    height=100,
                    help="Any specific requirements for the content"
                )
            
            # Model Selection
            st.markdown("---")
            st.subheader("🤖 LLM Model Selection (Optional)")
            
            # Model input field - simple text input
            model_name = st.text_input(
                "LLM Model (provider:model-name):",
                placeholder="e.g., gemini:gemini-3-pro, openai:gpt-4o-mini, claude:claude-3-5-sonnet-20241022",
                help="Enter model in format 'provider:model-name'. Leave empty to use default OpenAI model. Examples: 'gemini:gemini-3-pro', 'openai:gpt-4o', 'claude:claude-3-5-sonnet-20241022', 'grok:mixtral-8x7b-32768'",
                key="model_name_input"
            )
            
            # Model info expander (always available)
            with st.expander("ℹ️ Model Selection Help", expanded=False):
                st.markdown("""
                **Model Format:** `provider:model-name`
                
                **Supported Providers:**
                - **OpenAI**: `openai:gpt-4o-mini`, `openai:gpt-4o`, `openai:gpt-4-turbo`
                - **Gemini**: `gemini:gemini-pro`, `gemini:gemini-1.5-pro`, `gemini:gemini-3-pro`
                - **Claude**: `claude:claude-3-5-sonnet-20241022`, `claude:claude-3-opus-20240229`
                - **Groq**: `grok:mixtral-8x7b-32768`, `grok:llama-3-70b-8192`
                
                **Examples:**
                - `gemini:gemini-3-pro`
                - `openai:gpt-4o-mini`
                - `claude:claude-3-5-sonnet-20241022`
                - `grok:mixtral-8x7b-32768`
                
                **Notes:** 
                - API keys must be set in environment variables or `config.env`
                - If a provider/model is invalid or unavailable, the system will fallback to default OpenAI
                - Leave empty to use the system's default model configuration
                """)
            
            # Validate model format if provided
            if model_name and model_name.strip():
                model_name = model_name.strip()
                # Validate format
                if ":" not in model_name:
                    st.warning("⚠️ Model format should be 'provider:model-name' (e.g., 'gemini:gemini-3-pro')")
                else:
                    parts = model_name.split(":", 1)
                    if not parts[0].strip() or not parts[1].strip():
                        st.warning("⚠️ Invalid format. Use 'provider:model-name' (e.g., 'gemini:gemini-3-pro')")
                    else:
                        st.info(f"✅ **Using Model:** `{model_name}`")
            else:
                model_name = None  # Ensure it's None if empty
                st.info("ℹ️ **Using default model** (OpenAI from system configuration)")
            
            # Submit Button
            st.markdown("---")
            submitted = st.form_submit_button(
                "🚀 Generate Content",
                type="primary",
                use_container_width=True
            )
        
        # Process Form Submission
        if submitted:
            # Validation
            if not selected_chapters or not any(ch.strip() for ch in selected_chapters):
                st.error("❌ Please enter at least one chapter name")
                st.stop()
            
            # Automatically determine content_scope based on topic presence
            # If topics are provided, it's topic-wise; otherwise, it's full chapter
            # Note: content_scope must be exactly "Full Chapter" or "Topic wise" (enum values)
            topic_provided = topics_list and len(topics_list) > 0 and any(t.strip() for t in topics_list)
            if topic_provided:
                content_scope = "Topic wise"
            else:
                content_scope = "Full Chapter"
            
            # Automatically determine content format based on content type
            # Teacher Notes always use "Existing Slide format", Chapter has no format
            if content_type == "Teacher Notes":
                content_format_detail = "Existing Slide format"
            else:  # Chapter
                content_format_detail = None
            
            is_full_chapter = not topic_provided
            
            # Prepare request data with multiple chapters and topics
            # Ensure topic is None (not empty string) if not provided, to match Pydantic model
            primary_topic = topic.strip() if topic and topic.strip() else None
            if not primary_topic and topics_list and any(t.strip() for t in topics_list):
                primary_topic = topics_list[0].strip() if topics_list[0].strip() else None
            
            request_data = {
                "subject": subject,
                "grade": grade,
                "chapter": chapter.strip() if chapter else (selected_chapters[0] if selected_chapters else ""),
                "chapters": [ch.strip() for ch in selected_chapters if ch.strip()],  # Send list of chapters (cleaned)
                "topic": primary_topic,  # Use None instead of empty string for Pydantic validation
                "topics": [t.strip() for t in topics_list if t.strip()],  # Send list of topics
                "content_type": content_type,
                "content_format": content_format_detail if content_type == "Teacher Notes" else None,
                "content_scope": content_scope,
                "is_full_chapter": is_full_chapter,
                "prep_level": prep_level
            }
            
            # Only add additional_requirements if it's not empty
            if additional_requirements and additional_requirements.strip():
                request_data["additional_requirements"] = additional_requirements.strip()
            
            # Add model_name if selected
            if model_name and model_name.strip():
                request_data["model_name"] = model_name.strip()
                # Store in session state for display in results
                st.session_state.last_used_model = model_name.strip()
                st.info(f"🤖 **Using Model:** `{model_name}`")
            
            # Show progress and stop button area
            progress_bar = st.progress(0)
            status_text = st.empty()
            stop_button_placeholder = st.empty()
            
            status_text.info("🔄 Generating content... This may take a few moments.")
            progress_bar.progress(20)
            
            # Show stop button immediately
            with stop_button_placeholder.container():
                col_info, col_stop = st.columns([3, 1])
                with col_info:
                    st.markdown("**Generation in progress...**")
                with col_stop:
                    stop_clicked = st.button("⏹️ Stop Generation", type="secondary", use_container_width=True, key="stop_current_gen")
                    if stop_clicked:
                        try:
                            stop_result = stop_current_generation()
                            if stop_result.get("status") == "success":
                                st.success("⏹️ **Stop request sent!** Generation will be cancelled.")
                                st.session_state.generation_stopped = True
                                st.rerun()
                            else:
                                st.error(f"Failed to stop: {stop_result.get('message', 'Unknown error')}")
                        except Exception as e:
                            st.error(f"Error stopping generation: {str(e)}")
            
            # Generate content (blocking call)
            # Note: The stop functionality works by setting a cancellation flag
            # that is checked during generation. Clicking stop will cancel at the next checkpoint.
            try:
                # Check if stop was requested before starting
                if st.session_state.get('generation_stopped', False):
                    st.session_state.generation_stopped = False
                    result = {"status": "cancelled", "message": "Generation was stopped before starting"}
                else:
                    # Generate content (blocking call)
                    with st.spinner("Generating content using AI agents..."):
                        result = generate_content(request_data)
                        progress_bar.progress(80)
                
                # Store workflow ID if available (for future reference)
                if result.get("workflow_id"):
                    st.session_state.current_workflow_id = result.get("workflow_id")
                
            except Exception as e:
                result = {"status": "error", "error": str(e)}
                # Show error details
                error_str = str(e)
                if "400" in error_str or "Bad Request" in error_str:
                    status_text.error(f"❌ **Validation Error (400 Bad Request)**")
                    status_text.error(f"**Details:** {error_str}")
                    status_text.info("💡 **Tip:** Make sure all required fields are filled correctly. For 'Full Chapter' content, topic can be empty.")
                else:
                    status_text.error(f"❌ **Error:** {error_str}")
            finally:
                progress_bar.progress(100)
                progress_bar.empty()
                status_text.empty()
                stop_button_placeholder.empty()
                # Clear stop flag
                if 'generation_stopped' in st.session_state:
                    del st.session_state.generation_stopped
            
            # Display results
            if result.get("status") == "error":
                # Show detailed error information
                error_msg = result.get("error", "Unknown error")
                error_detail = result.get("detail", "")
                status_code = result.get("status_code", "")
                
                st.error(f"❌ **Error:** {error_msg}")
                if error_detail:
                    st.error(f"**Details:** {error_detail}")
                if status_code:
                    st.info(f"**Status Code:** {status_code}")
                
                # Show helpful tips for common errors
                if status_code == 400 or "400" in str(error_msg):
                    with st.expander("💡 Troubleshooting Tips"):
                        st.markdown("""
                        **Common causes of 400 Bad Request:**
                        1. Missing required fields (subject, grade, chapter)
                        2. Invalid content type or scope values
                        3. Topic required for "Topic wise" content but not provided
                        4. Invalid format for optional fields
                        
                        **For Full Chapter content:**
                        - Topic can be empty or not provided
                        - Content scope should be "Full Chapter"
                        
                        **For Topic-wise content:**
                        - Topic must be provided
                        - Content scope should be "Topic wise"
                        """)
            elif result.get("status") == "cancelled":
                st.warning("⏹️ **Generation Cancelled**")
                st.info("The content generation was stopped by the user.")
                if result.get("workflow_id"):
                    st.code(f"Workflow ID: {result.get('workflow_id')}")
            elif result.get("status") == "completed" or result.get("status") == "success":
                st.success("✅ **Content Generated Successfully!**")
                
                # Create tabs for different views
                tab1, tab2, tab3, tab4 = st.tabs([
                    "📄 Content", 
                    "📝 LaTeX", 
                    "✅ Validation", 
                    "📊 Details"
                ])
                
                # Tab 1: Generated Content
                with tab1:
                    st.subheader("📄 Generated Content")
                    
                    # Support both nested and flat structure
                    content_data = result.get("content", result)
                    metadata = content_data.get("metadata", {})
                    
                    # Try multiple locations for metadata
                    display_subject = metadata.get("subject") or result.get("subject") or subject
                    display_grade = metadata.get("grade") or result.get("grade") or grade
                    display_chapter = metadata.get("chapter") or result.get("chapter") or chapter
                    display_topic = metadata.get("topic") or result.get("topic") or topic
                    
                    # Metadata
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Subject", display_subject)
                    with col2:
                        st.metric("Grade", display_grade)
                    with col3:
                        st.metric("Chapter", display_chapter)
                    with col4:
                        st.metric("Topic", display_topic)
                    
                    st.markdown("---")
                    
                    # Main Content - try multiple possible locations
                    main_content = (content_data.get("main_content") or 
                                  result.get("generated_content") or 
                                  "")
                    
                    # Get sections from multiple possible locations
                    sections = (content_data.get("sections") or 
                              result.get("generated_sections") or 
                              [])
                    
                    # Also check if main_content is empty but we have sections
                    if not main_content and sections:
                            main_content_parts = []
                            for section in sections:
                                # Handle both dict and object-like structures
                                if isinstance(section, dict):
                                    subtopic = section.get("subtopic", "")
                                    content = section.get("content", "")
                                else:
                                    # Handle Pydantic models or other objects
                                    subtopic = getattr(section, "subtopic", "") or (section.get("subtopic") if hasattr(section, "get") else "")
                                    content = getattr(section, "content", "") or (section.get("content") if hasattr(section, "get") else "")
                                
                                if subtopic and content:
                                    main_content_parts.append(f"## {subtopic}\n\n{content}")
                                elif content:
                                    main_content_parts.append(content)
                            
                            if main_content_parts:
                                main_content = "\n\n---\n\n".join(main_content_parts)
                    
                    # Display main content prominently
                    if main_content:
                        st.markdown("### 📝 Content Preview")
                        # Use a container with better styling
                        with st.container():
                            # Use st.markdown with unsafe_allow_html=False for security
                            st.markdown(main_content, unsafe_allow_html=False)
                            st.markdown("---")
                    else:
                        st.warning("⚠️ Content preview not available")
                        # Show raw content data for debugging
                        with st.expander("🔍 Debug: View Content Data"):
                            st.json(content_data)
                    
                    # Subtopics - try multiple locations
                    subtopics = (content_data.get("subtopics") or 
                               result.get("subtopics") or 
                               [])
                    if subtopics:
                        st.markdown("### 📋 Generated Subtopics")
                        subtopics_text = "\n".join([f"{i}. **{subtopic}**" for i, subtopic in enumerate(subtopics, 1)])
                        st.markdown(subtopics_text)
                        st.markdown("---")
                    
                    # Sections - Display prominently (already retrieved above)
                    if sections:
                        st.markdown("### 📚 Generated Sections")
                        col_info1, col_info2 = st.columns(2)
                        with col_info1:
                            st.info(f"**Total Sections:** {len(sections)}")
                        with col_info2:
                            total_words = sum(s.get("word_count", 0) for s in sections if isinstance(s, dict))
                            if total_words > 0:
                                st.info(f"**Total Words:** {total_words:,}")
                        
                        for i, section in enumerate(sections, 1):
                            # Handle both dict and object-like structures
                            if isinstance(section, dict):
                                section_number = section.get("section_number", i)
                                subtopic = section.get("subtopic", f"Section {section_number}")
                                content = section.get("content", "")
                                word_count = section.get("word_count", 0)
                            else:
                                # Handle Pydantic models or other objects
                                section_number = getattr(section, "section_number", None) or (section.get("section_number") if hasattr(section, "get") else i)
                                subtopic = getattr(section, "subtopic", None) or (section.get("subtopic") if hasattr(section, "get") else f"Section {section_number}")
                                content = getattr(section, "content", None) or (section.get("content") if hasattr(section, "get") else "")
                                word_count = getattr(section, "word_count", None) or (section.get("word_count") if hasattr(section, "get") else 0)
                            
                            # Ensure we have valid values
                            if not section_number:
                                section_number = i
                            if not subtopic:
                                subtopic = f"Section {section_number}"
                            
                            # Create an expandable section with better styling
                            section_title = f"📖 **Section {section_number}: {subtopic}**"
                            if word_count and word_count > 0:
                                section_title += f" ({word_count} words)"
                            
                            with st.expander(section_title, expanded=(i == 1)):
                                if content:
                                    st.markdown(content, unsafe_allow_html=False)
                                else:
                                    st.info("No content for this section")
                        
                        st.markdown("---")
                    
                    # Summary if available
                    summary = content_data.get("summary")
                    if summary:
                        st.markdown("### 📊 Summary")
                        st.info(summary)
                
                # Tab 2: LaTeX Code
                with tab2:
                    st.subheader("📝 LaTeX Output")
                    
                    # Support both nested and flat structure
                    latex_data = result.get("latex_output", result)
                    latex_content = (latex_data.get("latex_content") or 
                                   result.get("latex_content") or 
                                   "")
                    
                    if latex_content:
                        # Show LaTeX info in columns
                        col_info1, col_info2, col_info3 = st.columns(3)
                        with col_info1:
                            latex_length = len(latex_content)
                            st.metric("LaTeX Length", f"{latex_length:,} chars")
                        with col_info2:
                            class_file = latex_data.get("class_file_used", "Unknown")
                            st.metric("Class File", class_file)
                        with col_info3:
                            pages = latex_data.get("estimated_pages", "N/A")
                            st.metric("Est. Pages", pages)
                        
                        # Compilation status
                        compilation_ready = latex_data.get("compilation_ready", False)
                        if compilation_ready:
                            st.success("✅ LaTeX is compilation-ready")
                        else:
                            st.warning("⚠️ LaTeX may require adjustments before compilation")
                        
                        st.markdown("---")
                        
                        # Display LaTeX code prominently in a scrollable container
                        st.markdown("### LaTeX Source Code")
                        st.code(latex_content, language="latex")
                        
                        st.markdown("---")
                        
                        # Download option
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.info("💡 **Tip:** Copy the LaTeX code above or download it as a `.tex` file to compile with a LaTeX processor.")
                        with col2:
                            # Generate filename from metadata
                            filename_subject = result.get("content", {}).get("metadata", {}).get("subject", subject)
                            filename_topic = result.get("content", {}).get("metadata", {}).get("topic", topic)
                            safe_filename = f"{filename_subject}_{filename_topic.replace(' ', '_')}.tex"
                            st.download_button(
                                label="📥 Download .tex",
                                data=latex_content,
                                file_name=safe_filename,
                                mime="text/plain",
                                use_container_width=True
                            )
                        
                        # Show LaTeX preview info
                        st.markdown("---")
                        st.markdown("### 📄 LaTeX Preview Instructions")
                        st.info("""
                        **To view the rendered LaTeX document:**
                        1. Download the `.tex` file above
                        2. Compile it using a LaTeX processor (e.g., Overleaf, TeX Live, MiKTeX)
                        3. Or use an online LaTeX editor like [Overleaf](https://www.overleaf.com)
                        """)
                    else:
                        st.warning("⚠️ LaTeX content not available")
                        st.info("The LaTeX converter agent may not have generated output. Check the workflow details tab for more information.")
                
                # Tab 3: Validation
                with tab3:
                    st.subheader("✅ Content Validation")
                    
                    # Support both nested and flat structure
                    validation = result.get("validation", result)
                    
                    # Check if we have validation data
                    has_validation = (validation.get("score") is not None or 
                                    validation.get("feedback") or 
                                    result.get("validation_feedback"))
                    
                    if has_validation:
                        score = validation.get("score", 8.0)  # Default score
                        feedback = (validation.get("feedback") or 
                                  result.get("validation_feedback") or 
                                  "No feedback available")
                        age_appropriate = validation.get("age_appropriate", True)
                        
                        # Score display with visual indicators
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            # Color code the score
                            if score >= 8:
                                st.metric("Quality Score", f"{score}/10", delta="Excellent", delta_color="normal")
                            elif score >= 6:
                                st.metric("Quality Score", f"{score}/10", delta="Good", delta_color="normal")
                            else:
                                st.metric("Quality Score", f"{score}/10", delta="Needs Improvement", delta_color="inverse")
                        
                        with col2:
                            status = "✅ Yes" if age_appropriate else "❌ No"
                            delta = "Appropriate" if age_appropriate else "Review Needed"
                            st.metric("Age Appropriate", status, delta=delta, delta_color="normal" if age_appropriate else "inverse")
                        
                        with col3:
                            # Calculate word count if available
                            content_data = result.get("content", {})
                            sections = content_data.get("sections", [])
                            total_words = sum(s.get("word_count", 0) for s in sections if isinstance(s, dict))
                            if total_words > 0:
                                st.metric("Total Words", f"{total_words:,}")
                        
                        st.markdown("---")
                        
                        # Additional ratings if available
                        if validation.get("clarity_rating") is not None or validation.get("engagement_rating") is not None:
                            st.markdown("---")
                            rating_cols = st.columns(2)
                            if validation.get("clarity_rating") is not None:
                                with rating_cols[0]:
                                    clarity = validation.get("clarity_rating", 0)
                                    st.metric("Clarity Rating", f"{clarity:.1f}/10")
                            if validation.get("engagement_rating") is not None:
                                with rating_cols[1]:
                                    engagement = validation.get("engagement_rating", 0)
                                    st.metric("Engagement Rating", f"{engagement:.1f}/10")
                        
                        # Improvement suggestions if available
                        suggestions = validation.get("improvement_suggestions", [])
                        if suggestions:
                            st.markdown("---")
                            st.markdown("### 💡 Improvement Suggestions")
                            for suggestion in suggestions:
                                st.info(f"• {suggestion}")
                        
                        # Feedback - Display prominently
                        st.markdown("---")
                        st.markdown("### 📝 Validation Feedback")
                        # Use a container with better styling
                        with st.container():
                            st.markdown(feedback, unsafe_allow_html=False)
                    else:
                        st.warning("⚠️ Validation results not available")
                        st.info("The RLHF validator agent may not have processed the content. Check the workflow details tab for more information.")
                
                # Tab 4: Workflow Details
                with tab4:
                    st.subheader("📊 Workflow Details")
                    
                    workflow_id = result.get("workflow_id", "N/A")
                    execution_time = result.get("execution_time", 0)
                    steps_completed = result.get("steps_completed", [])
                    
                    # Metrics
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Workflow ID", workflow_id)
                        # Add copy button for workflow ID
                        if workflow_id != "N/A":
                            st.code(workflow_id, language=None)
                    with col2:
                        st.metric("Execution Time", f"{execution_time:.2f} seconds")
                    with col3:
                        # Display model used if available (from request or result)
                        used_model = result.get("model_name") or st.session_state.get("last_used_model") or "Default (OpenAI)"
                        model_display = used_model.split(":")[-1] if ":" in used_model else used_model
                        st.metric("Model Used", model_display)
                        if ":" in used_model:
                            provider = used_model.split(":")[0]
                            st.caption(f"Provider: {provider}")
                    
                    st.markdown("---")
                    
                    # Quick access to chat interface
                    if workflow_id != "N/A":
                        st.info("💬 **Want to edit this content?** Copy the Workflow ID above and go to the '💬 Chat & Edit Content' tab to make changes using natural language prompts!")
                        # Store workflow ID in session state for auto-fill in chat tab
                        st.session_state.chat_workflow_id = workflow_id
                        st.success(f"✅ Workflow ID '{workflow_id}' is ready! Switch to the '💬 Chat & Edit Content' tab to edit.")
                    
                    st.markdown("---")
                    
                    # Steps completed
                    if steps_completed:
                        st.markdown("### ✅ Steps Completed")
                        for i, step in enumerate(steps_completed, 1):
                            st.success(f"{i}. {step}")
                    else:
                        st.info("No steps recorded in the workflow")
                    
                    st.markdown("---")
                    
                    # Agent information
                    st.markdown("### 🤖 Agent Information")
                    agents_used = result.get("agents_used", [])
                    if agents_used:
                        for agent in agents_used:
                            st.write(f"• **{agent}**")
                    else:
                        st.info("Agent information not available")
                    
                    st.markdown("---")
                    
                    # Full JSON response (expandable)
                    with st.expander("📋 View Full JSON Response (Debug)"):
                        st.json(result)
        
            elif result.get("status") == "error":
                st.error(f"❌ **Error:** {result.get('error', 'Unknown error occurred')}")
                if "detail" in result:
                    st.error(f"**Details:** {result['detail']}")
                if "full_error" in result:
                    with st.expander("🔍 View Full Error Details"):
                        st.json(result['full_error'])
            else:
                st.warning("⚠️ **Unexpected response format**")
                with st.expander("View Response"):
                    st.json(result)
    
    # Tab 2: Upload Resources
    with tab_upload:
        st.header("📤 Upload Educational Resources")
        st.markdown("Upload files to enhance content generation with metadata")
        
        # Add metadata fields for uploads
        with st.expander("📋 Add Metadata (Optional)", expanded=True):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                upload_class = st.selectbox(
                    "Class/Grade:",
                    [""] + [f"Grade {i}" for i in range(1, 13)],
                    help="Select the target class/grade for this resource"
                )
            
            with col2:
                upload_subject = st.selectbox(
                    "Subject:",
                    ["", "Mathematics", "Science", "Physics", "Chemistry", "Biology", 
                     "English", "History", "Geography", "Computer Science"],
                    help="Select the subject for this resource"
                )
            
            with col3:
                upload_topics = st.text_input(
                    "Topics (comma-separated):",
                    placeholder="e.g., Algebra, Equations, Real Numbers",
                    help="Enter related topics separated by commas"
                )
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Choose a file to upload",
            type=['pdf', 'docx', 'txt', 'md', 'tex'],
            help="Upload educational resources to be used as context for content generation"
        )
        
        if uploaded_file is not None:
            st.info(f"📄 **File selected:** {uploaded_file.name}")
            st.info(f"📊 **File size:** {uploaded_file.size} bytes")
            st.info(f"📋 **File type:** {uploaded_file.type}")
            
            # Display file content preview
            if uploaded_file.type == "text/plain" or uploaded_file.name.endswith('.txt'):
                content = uploaded_file.read().decode("utf-8")
                st.text_area("File Preview:", content[:1000], height=200, disabled=True)
                uploaded_file.seek(0)  # Reset file pointer
            elif uploaded_file.name.endswith('.md'):
                content = uploaded_file.read().decode("utf-8")
                st.markdown("**File Preview:**")
                st.markdown(content[:1000])
                uploaded_file.seek(0)  # Reset file pointer
            
            # Upload button
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🚀 Upload File", type="primary"):
                    with st.spinner("Uploading file..."):
                        file_data = uploaded_file.read()
                        result = upload_file(file_data, uploaded_file.name)
                        
                        if result.get("status") == "success":
                            st.success(f"✅ File uploaded successfully!")
                            
                            # Display upload info with metadata
                            upload_info = {
                                **result,
                                "metadata": {
                                    "class": upload_class if upload_class else "Not specified",
                                    "subject": upload_subject if upload_subject else "Not specified",
                                    "topics": [t.strip() for t in upload_topics.split(",")] if upload_topics else []
                                }
                            }
                            
                            st.json(upload_info)
                            st.info(f"💡 **Tip:** This file can be used for generating content for {upload_subject or 'any subject'} in {upload_class or 'any grade'}")
                        else:
                            st.error(f"❌ Upload failed: {result.get('error', 'Unknown error')}")
            
            with col2:
                if st.button("📋 List Uploads"):
                    uploads = list_uploads()
                    if uploads.get("uploads"):
                        st.markdown("### Uploaded Files")
                        for upload in uploads["uploads"]:
                            st.write(f"📄 **{upload['filename']}** ({upload['size']} bytes)")
                    else:
                        st.info("No files uploaded yet")
        
        # List existing uploads
        st.markdown("---")
        st.subheader("📁 Existing Uploads")
        if st.button("🔄 Refresh File List"):
            uploads = list_uploads()
            if uploads.get("uploads"):
                for upload in uploads["uploads"]:
                    with st.expander(f"📄 {upload['filename']}"):
                        st.write(f"**Size:** {upload['size']} bytes")
                        st.write(f"**Type:** {upload['extension']}")
                        st.write(f"**Modified:** {upload['modified']}")
            else:
                st.info("No files uploaded yet")
    
    # Tab 3: Chat Interface for Real-time Content Editing
    with tab_memory:
        st.header("💬 Chat Interface - Real-time Content Editing")
        st.markdown("**Edit previously generated content in real-time by providing natural language prompts**")
        st.info("💡 **How to use:** Enter a Workflow ID and describe what you want to change (e.g., 'Remove this topic', 'Add more examples', 'Change the introduction'). The system will regenerate the entire content with your changes.")
        
        # Auto-fill workflow ID if coming from generation view
        default_workflow_id = st.session_state.get('chat_workflow_id', '')
        if default_workflow_id:
            # Clear it after use
            del st.session_state.chat_workflow_id
        
        workflow_id = st.text_input(
            "Workflow ID:",
            value=default_workflow_id,
            placeholder="Enter the workflow ID from a previous generation",
            help="Get this from the 'Workflow Details' tab after generating content, or click 'Go to Chat Interface' button"
        )
        
        if workflow_id:
            # Get edit history
            try:
                history_response = requests.get(
                    f"{API_BASE_URL}/api/v1/content/memory/{workflow_id}/history",
                    timeout=100
                )
                if history_response.status_code == 200:
                    history_data = history_response.json()
                    edit_history = history_data.get("edit_history", [])
                    
                    if edit_history:
                        st.subheader("📜 Edit History")
                        for i, edit in enumerate(edit_history, 1):
                            st.write(f"**Edit {i}:** {edit.get('query', 'N/A')}")
                            st.caption(f"Time: {edit.get('timestamp', 'N/A')}")
                            st.markdown("---")
            except:
                pass
            
            # Edit query input - Chat-like interface
            st.subheader("💬 Chat with Content Editor")
            st.markdown("**Enter your edit request in natural language. Examples:**")
            st.markdown("- *'Remove the topic about X'*")
            st.markdown("- *'Add more examples to section Y'*")
            st.markdown("- *'Change the introduction to be more engaging'*")
            st.markdown("- *'Simplify the explanation of concept Z'*")
            
            edit_query = st.text_area(
                "Your Edit Request:",
                placeholder="e.g., 'Remove this topic', 'Add more examples', 'Change the introduction', 'Simplify section 3'",
                help="Describe what you want to change in the content. The system will regenerate the entire output with your changes.",
                height=120,
                key=f"edit_query_{workflow_id}"
            )
            
            col_btn1, col_btn2 = st.columns([1, 4])
            with col_btn1:
                apply_edit = st.button("🔄 Apply Edit & Regenerate", type="primary", use_container_width=True)
            
            if apply_edit:
                if edit_query.strip():
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    status_text.info("🔄 Processing your edit request and regenerating content... This may take a few moments.")
                    progress_bar.progress(20)
                    
                    edit_request = {
                        "workflow_id": workflow_id,
                        "edit_query": edit_query.strip()
                    }
                    
                    try:
                        with st.spinner("Applying edit and regenerating content..."):
                            edit_response = requests.post(
                                f"{API_BASE_URL}/api/v1/content/memory/edit",
                                json=edit_request,
                                timeout=600
                            )
                            progress_bar.progress(80)
                        
                        if edit_response.status_code == 200:
                            result = edit_response.json()
                            progress_bar.progress(100)
                            progress_bar.empty()
                            status_text.empty()
                            
                            st.success("✅ **Content Updated and Regenerated Successfully!**")
                            st.markdown("---")
                            
                            # Display full updated content (similar to generation view)
                            updated_result = result.get("updated_content", {})
                            
                            if updated_result:
                                # Create tabs for different views of updated content
                                edit_tab1, edit_tab2, edit_tab3, edit_tab4 = st.tabs([
                                    "📄 Updated Content", 
                                    "📝 Updated LaTeX", 
                                    "✅ Updated Validation", 
                                    "📊 Edit Details"
                                ])
                                
                                # Tab 1: Updated Content
                                with edit_tab1:
                                    st.subheader("📄 Regenerated Content")
                                    
                                    # Support both nested and flat structure
                                    content_data = updated_result.get("content", updated_result)
                                    metadata = content_data.get("metadata", {})
                                    
                                    # Metadata
                                    col1, col2, col3, col4 = st.columns(4)
                                    with col1:
                                        st.metric("Subject", metadata.get("subject", "N/A"))
                                    with col2:
                                        st.metric("Grade", metadata.get("grade", "N/A"))
                                    with col3:
                                        st.metric("Chapter", metadata.get("chapter", "N/A"))
                                    with col4:
                                        st.metric("Topic", metadata.get("topic", "N/A") or "Full Chapter")
                                    
                                    st.markdown("---")
                                    
                                    # Main Content
                                    main_content = (content_data.get("main_content") or 
                                                  updated_result.get("generated_content") or 
                                                  "")
                                    
                                    # Get sections
                                    sections = (content_data.get("sections") or 
                                              updated_result.get("generated_sections") or 
                                              [])
                                    
                                    # Build content from sections if main_content is empty
                                    if not main_content and sections:
                                        main_content_parts = []
                                        for section in sections:
                                            if isinstance(section, dict):
                                                subtopic = section.get("subtopic", "")
                                                content = section.get("content", "")
                                            else:
                                                subtopic = getattr(section, "subtopic", "") or (section.get("subtopic") if hasattr(section, "get") else "")
                                                content = getattr(section, "content", "") or (section.get("content") if hasattr(section, "get") else "")
                                            
                                            if subtopic and content:
                                                main_content_parts.append(f"## {subtopic}\n\n{content}")
                                            elif content:
                                                main_content_parts.append(content)
                                        
                                        if main_content_parts:
                                            main_content = "\n\n---\n\n".join(main_content_parts)
                                    
                                    # Display main content
                                    if main_content:
                                        st.markdown("### 📝 Content Preview")
                                        st.markdown(main_content, unsafe_allow_html=False)
                                        st.markdown("---")
                                    else:
                                        st.warning("⚠️ Content preview not available")
                                    
                                    # Display sections
                                    if sections:
                                        st.markdown("### 📚 Content Sections")
                                        for i, section in enumerate(sections, 1):
                                            if isinstance(section, dict):
                                                section_number = section.get("section_number", i)
                                                subtopic = section.get("subtopic", f"Section {section_number}")
                                                content = section.get("content", "")
                                                word_count = section.get("word_count", 0)
                                            else:
                                                section_number = getattr(section, "section_number", None) or i
                                                subtopic = getattr(section, "subtopic", None) or f"Section {section_number}"
                                                content = getattr(section, "content", None) or ""
                                                word_count = getattr(section, "word_count", None) or 0
                                            
                                            section_title = f"📖 **Section {section_number}: {subtopic}**"
                                            if word_count and word_count > 0:
                                                section_title += f" ({word_count} words)"
                                            
                                            with st.expander(section_title, expanded=(i == 1)):
                                                if content:
                                                    st.markdown(content, unsafe_allow_html=False)
                                                else:
                                                    st.info("No content for this section")
                                
                                # Tab 2: Updated LaTeX
                                with edit_tab2:
                                    st.subheader("📝 Updated LaTeX Output")
                                    
                                    latex_data = updated_result.get("latex_output", updated_result)
                                    latex_content = (latex_data.get("latex_content") or 
                                                   updated_result.get("latex_content") or 
                                                   "")
                                    
                                    if latex_content:
                                        col_info1, col_info2, col_info3 = st.columns(3)
                                        with col_info1:
                                            st.metric("LaTeX Length", f"{len(latex_content):,} chars")
                                        with col_info2:
                                            st.metric("Class File", latex_data.get("class_file_used", "Unknown"))
                                        with col_info3:
                                            st.metric("Est. Pages", latex_data.get("estimated_pages", "N/A"))
                                        
                                        st.markdown("---")
                                        st.markdown("### LaTeX Source Code")
                                        st.code(latex_content, language="latex")
                                        
                                        st.markdown("---")
                                        st.download_button(
                                            label="📥 Download Updated .tex",
                                            data=latex_content,
                                            file_name=f"updated_{workflow_id}.tex",
                                            mime="text/plain",
                                            use_container_width=True
                                        )
                                    else:
                                        st.warning("⚠️ LaTeX content not available")
                                
                                # Tab 3: Updated Validation
                                with edit_tab3:
                                    st.subheader("✅ Updated Validation")
                                    
                                    validation = updated_result.get("validation", {})
                                    if validation.get("score") is not None:
                                        score = validation.get("score", 8.0)
                                        feedback = validation.get("feedback", "No feedback available")
                                        
                                        col1, col2 = st.columns(2)
                                        with col1:
                                            if score >= 8:
                                                st.metric("Quality Score", f"{score}/10", delta="Excellent", delta_color="normal")
                                            elif score >= 6:
                                                st.metric("Quality Score", f"{score}/10", delta="Good", delta_color="normal")
                                            else:
                                                st.metric("Quality Score", f"{score}/10", delta="Needs Improvement", delta_color="inverse")
                                        
                                        with col2:
                                            age_appropriate = validation.get("age_appropriate", True)
                                            status = "✅ Yes" if age_appropriate else "❌ No"
                                            st.metric("Age Appropriate", status)
                                        
                                        st.markdown("---")
                                        st.markdown("### 📝 Validation Feedback")
                                        st.markdown(feedback, unsafe_allow_html=False)
                                    else:
                                        st.info("Validation data not available")
                                
                                # Tab 4: Edit Details
                                with edit_tab4:
                                    st.subheader("📊 Edit Details")
                                    
                                    col1, col2 = st.columns(2)
                                    with col1:
                                        st.metric("Workflow ID", workflow_id)
                                    with col2:
                                        st.metric("Edit Query", edit_query)
                                    
                                    st.markdown("---")
                                    st.markdown("### 📝 Your Edit Request")
                                    st.info(f"**'{edit_query}'**")
                                    
                                    st.markdown("---")
                                    st.markdown("### 📋 Full Response")
                                    with st.expander("View Full JSON Response"):
                                        st.json(result)
                        else:
                            progress_bar.empty()
                            status_text.empty()
                            st.error(f"❌ Edit failed: {edit_response.text}")
                            if edit_response.status_code == 404:
                                st.info("💡 Make sure the Workflow ID is correct and the content was generated successfully.")
                    except Exception as e:
                        progress_bar.empty()
                        status_text.empty()
                        st.error(f"❌ Error applying edit: {str(e)}")
                        st.info("💡 Please check that the API server is running and the Workflow ID is valid.")
                else:
                    st.warning("⚠️ Please enter an edit query to proceed")
        else:
            st.info("💡 **Tip:** After generating content, copy the Workflow ID from the 'Workflow Details' tab and paste it here to edit the content.")

if __name__ == "__main__":
    main()
