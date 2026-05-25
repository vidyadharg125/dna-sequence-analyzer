"""
3D DNA Helix Visualization Module
Creates interactive 3D double helix DNA model for Streamlit
"""

import math
import streamlit as st
from typing import List, Tuple
import plotly.graph_objects as go

def generate_helix_html(sequence: str, mutations: List[Tuple[int, str, str]] = None, height: int = 600) -> str:
    """
    Generate 3D DNA helix visualization as HTML using Three.js
    
    Args:
        sequence: DNA sequence string (ATCG)
        mutations: List of (position, original_base, mutated_base) tuples
        height: Height of visualization in pixels
    
    Returns:
        HTML string for embedding in Streamlit
    """
    
    mutation_positions = set()
    if mutations:
        mutation_positions = {pos for pos, _, _ in mutations}
    
    # Color mapping for bases
    base_colors = {
        'A': '0xff0000',  # Red
        'T': '0x0000ff',  # Blue
        'G': '0xffff00',  # Yellow
        'C': '0x00ff00'   # Green
    }
    
    # Generate helix points
    helix_data = []
    radius = 3
    height_per_base = 0.34
    bases_per_turn = 10
    
    seq_len = len(sequence)
    
    for i, base in enumerate(sequence):
        # Calculate position on helix
        angle = (i / bases_per_turn) * 2 * math.pi
        x = radius * math.cos(angle)
        z = radius * math.sin(angle)
        y = i * height_per_base
        
        # Complementary base on opposite strand
        complement = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
        comp_base = complement[base]
        
        # Opposite strand position
        comp_angle = angle + math.pi
        comp_x = radius * math.cos(comp_angle)
        comp_z = radius * math.sin(comp_angle)
        
        # Check if mutated
        is_mutated = i in mutation_positions
        
        helix_data.append({
            'index': i,
            'base': base,
            'x': x,
            'y': y,
            'z': z,
            'comp_base': comp_base,
            'comp_x': comp_x,
            'comp_z': comp_z,
            'color': base_colors.get(base, '0xffffff'),
            'comp_color': base_colors.get(comp_base, '0xffffff'),
            'mutated': is_mutated
        })
    
    # Generate Three.js visualization
    html = f"""
    <html>
    <head>
        <style>
            body {{ margin: 0; overflow: hidden; background: #000; }}
            canvas {{ display: block; }}
            #info {{
                position: absolute;
                top: 10px;
                left: 10px;
                color: white;
                font-family: Arial;
                font-size: 12px;
                background: rgba(0,0,0,0.7);
                padding: 10px;
                border-radius: 5px;
            }}
        </style>
    </head>
    <body>
        <div id="info">
            <div>🧬 3D DNA Double Helix</div>
            <div>Length: {seq_len} bp</div>
            <div>Drag to rotate • Scroll to zoom</div>
        </div>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
        <script>
            // Scene setup
            const scene = new THREE.Scene();
            scene.background = new THREE.Color(0x000000);
            
            const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
            camera.position.z = 20;
            
            const renderer = new THREE.WebGLRenderer({{ antialias: true }});
            renderer.setSize(window.innerWidth, {height});
            renderer.setPixelRatio(window.devicePixelRatio);
            document.body.appendChild(renderer.domElement);
            
            // Helix data
            const helixData = {helix_data};
            
            // Create helix geometry
            const geometry = new THREE.BufferGeometry();
            const positions = [];
            const colors = [];
            
            // Strand 1 (top)
            for (let i = 0; i < helixData.length; i++) {{
                const point = helixData[i];
                positions.push(point.x, point.y, point.z);
                const col = new THREE.Color(point.color);
                colors.push(col.r, col.g, col.b);
            }}
            
            // Strand 2 (bottom)  
            for (let i = 0; i < helixData.length; i++) {{
                const point = helixData[i];
                positions.push(point.comp_x, point.y, point.comp_z);
                const col = new THREE.Color(point.comp_color);
                colors.push(col.r, col.g, col.b);
            }}
            
            geometry.setAttribute('position', new THREE.BufferAttribute(new Float32Array(positions), 3));
            geometry.setAttribute('color', new THREE.BufferAttribute(new Float32Array(colors), 3));
            
            // Create lines connecting bases
            const lineGeometry = new THREE.BufferGeometry();
            const linePositions = [];
            const lineColors = [];
            
            for (let i = 0; i < helixData.length; i++) {{
                const point = helixData[i];
                
                // Strand 1 point
                linePositions.push(point.x, point.y, point.z);
                
                // Strand 2 point
                linePositions.push(point.comp_x, point.y, point.comp_z);
                
                // Color - highlight mutations in bright white
                if (point.mutated) {{
                    lineColors.push(1, 1, 1); // White for mutation
                    lineColors.push(1, 1, 1);
                }} else {{
                    lineColors.push(0.5, 0.5, 0.5); // Gray for normal
                    lineColors.push(0.5, 0.5, 0.5);
                }}
            }}
            
            lineGeometry.setAttribute('position', new THREE.BufferAttribute(new Float32Array(linePositions), 3));
            lineGeometry.setAttribute('color', new THREE.BufferAttribute(new Float32Array(lineColors), 3));
            
            // Create line material
            const lineMaterial = new THREE.LineBasicMaterial({{ vertexColors: true, linewidth: 2 }});
            const lines = new THREE.LineSegments(lineGeometry, lineMaterial);
            scene.add(lines);
            
            // Create points for bases
            const pointMaterial = new THREE.PointsMaterial({{ size: 0.5, vertexColors: true, sizeAttenuation: true }});
            const points = new THREE.Points(geometry, pointMaterial);
            scene.add(points);
            
            // Add light
            const light = new THREE.PointLight(0xffffff, 1);
            light.position.set(10, 10, 10);
            scene.add(light);
            
            const ambientLight = new THREE.AmbientLight(0xffffff, 0.5);
            scene.add(ambientLight);
            
            // Mouse controls
            let isDragging = false;
            let previousMousePosition = {{ x: 0, y: 0 }};
            
            document.addEventListener('mousedown', (e) => {{
                isDragging = true;
                previousMousePosition = {{ x: e.clientX, y: e.clientY }};
            }});
            
            document.addEventListener('mousemove', (e) => {{
                if (isDragging) {{
                    const deltaX = e.clientX - previousMousePosition.x;
                    const deltaY = e.clientY - previousMousePosition.y;
                    
                    scene.rotation.y += deltaX * 0.01;
                    scene.rotation.x += deltaY * 0.01;
                    
                    previousMousePosition = {{ x: e.clientX, y: e.clientY }};
                }}
            }});
            
            document.addEventListener('mouseup', () => {{
                isDragging = false;
            }});
            
            // Zoom with scroll
            window.addEventListener('wheel', (e) => {{
                e.preventDefault();
                camera.position.z += e.deltaY * 0.01;
            }}, {{ passive: false }});
            
            // Handle window resize
            window.addEventListener('resize', () => {{
                camera.aspect = window.innerWidth / window.innerHeight;
                camera.updateProjectionMatrix();
                renderer.setSize(window.innerWidth, {height});
            }});
            
            // Animation loop
            function animate() {{
                requestAnimationFrame(animate);
                
                // Auto-rotate slowly
                scene.rotation.y += 0.0002;
                
                renderer.render(scene, camera);
            }}
            
            animate();
        </script>
    </body>
    </html>
    """
    
    return html


def generate_simple_helix_svg(sequence: str, mutations: List[Tuple[int, str, str]] = None, width: int = 800, height: int = 400) -> str:
    """
    Generate a simpler 2D SVG double helix visualization
    
    Args:
        sequence: DNA sequence string
        mutations: List of mutations
        width: SVG width
        height: SVG height
    
    Returns:
        SVG string
    """
    
    mutation_dict = {}
    if mutations:
        for pos, orig, new in mutations:
            mutation_dict[pos] = (orig, new)
    
    base_colors = {
        'A': '#FF0000',  # Red
        'T': '#0000FF',  # Blue
        'G': '#FFD700',  # Gold
        'C': '#00FF00'   # Green
    }
    
    seq_len = len(sequence)
    base_width = width / seq_len if seq_len > 0 else width
    
    svg_parts = [
        f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg" style="background: white; border: 1px solid #ccc; border-radius: 5px;">',
        '<defs>',
        '<style>',
        '.helix-label { font-size: 10px; font-family: monospace; text-anchor: middle; }',
        '.helix-base { font-size: 12px; font-weight: bold; text-anchor: middle; }',
        '.mutation-highlight { stroke: #FF00FF; stroke-width: 2; }',
        '</style>',
        '</defs>',
    ]
    
    # Draw strands as curves
    strand1_path = f'M 0 {height/2} Q {width/4} {height/4}, {width/2} {height/3} T {width} {height/2}'
    strand2_path = f'M 0 {height/2} Q {width/4} {3*height/4}, {width/2} {2*height/3} T {width} {height/2}'
    
    svg_parts.append(f'<path d="{strand1_path}" stroke="#888" stroke-width="2" fill="none" opacity="0.5"/>')
    svg_parts.append(f'<path d="{strand2_path}" stroke="#888" stroke-width="2" fill="none" opacity="0.5"/>')
    
    # Draw base pairs
    for i, base in enumerate(sequence):
        x = (i + 0.5) * base_width
        y1 = height / 3 + (i % 4) * 5
        y2 = 2 * height / 3 - (i % 4) * 5
        
        # Get complement
        complement = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
        comp_base = complement[base]
        
        # Draw connection line
        style = 'stroke: #FF00FF; stroke-width: 2;' if i in mutation_dict else 'stroke: #999; stroke-width: 1; opacity: 0.5;'
        svg_parts.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" style="{style}"/>')
        
        # Draw bases as circles with letter
        color1 = base_colors.get(base, '#CCCCCC')
        color2 = base_colors.get(comp_base, '#CCCCCC')
        
        svg_parts.append(f'<circle cx="{x}" cy="{y1}" r="8" fill="{color1}" stroke="black" stroke-width="1"/>')
        svg_parts.append(f'<text x="{x}" y="{y1+3}" class="helix-base">{base}</text>')
        
        svg_parts.append(f'<circle cx="{x}" cy="{y2}" r="8" fill="{color2}" stroke="black" stroke-width="1"/>')
        svg_parts.append(f'<text x="{x}" y="{y2+3}" class="helix-base">{comp_base}</text>')
        
        # Add position label every 5 bases
        if i % 5 == 0:
            svg_parts.append(f'<text x="{x}" y="25" class="helix-label">{i}</text>')
            svg_parts.append(f'<text x="{x}" y="{height-10}" class="helix-label">{i}</text>')
    
    # Add legend
    legend_y = 15
    legend_x = 10
    svg_parts.append(f'<text x="{legend_x}" y="{legend_y}" style="font-size: 12px; font-weight: bold;">Base Colors:</text>')
    
    legend_items = [('A', '#FF0000'), ('T', '#0000FF'), ('G', '#FFD700'), ('C', '#00FF00')]
    for idx, (base, color) in enumerate(legend_items):
        x_pos = legend_x + idx * 60
        svg_parts.append(f'<circle cx="{x_pos}" cy="{legend_y+15}" r="5" fill="{color}" stroke="black"/>')
        svg_parts.append(f'<text x="{x_pos+15}" y="{legend_y+18}" style="font-size: 11px;">{base}</text>')
    
    svg_parts.append('</svg>')
    
    return '\n'.join(svg_parts)


def generate_helix_plotly_figure(sequence: str, mutations: List[Tuple[int, str, str]] = None) -> go.Figure:
    """
    Generate a native Plotly 3D DNA helix figure.

    Using Plotly avoids iframe/CDN/WebGL issues that can cause a blank black canvas
    in embedded Three.js components.
    """

    mutation_positions = set()
    if mutations:
        mutation_positions = {pos for pos, _, _ in mutations}

    base_colors = {
        'A': '#FF4D4D',
        'T': '#4D79FF',
        'G': '#FFD24D',
        'C': '#4DCC66'
    }

    radius = 3
    height_per_base = 0.34
    bases_per_turn = 10

    strand1_x, strand1_y, strand1_z, strand1_text, strand1_color = [], [], [], [], []
    strand2_x, strand2_y, strand2_z, strand2_text, strand2_color = [], [], [], [], []
    bridge_x, bridge_y, bridge_z = [], [], []

    complement = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}

    for i, base in enumerate(sequence):
        angle = (i / bases_per_turn) * 2 * math.pi
        x = radius * math.cos(angle)
        z = radius * math.sin(angle)
        y = i * height_per_base

        comp_base = complement.get(base, 'N')
        comp_angle = angle + math.pi
        comp_x = radius * math.cos(comp_angle)
        comp_z = radius * math.sin(comp_angle)

        strand1_x.append(x)
        strand1_y.append(y)
        strand1_z.append(z)
        strand1_text.append(f"{i}: {base}")
        strand1_color.append(base_colors.get(base, '#CCCCCC'))

        strand2_x.append(comp_x)
        strand2_y.append(y)
        strand2_z.append(comp_z)
        strand2_text.append(f"{i}: {comp_base}")
        strand2_color.append(base_colors.get(comp_base, '#CCCCCC'))

        # Bridge between base pairs; break segments with None
        bridge_x.extend([x, comp_x, None])
        bridge_y.extend([y, y, None])
        bridge_z.extend([z, comp_z, None])

    mutation_x, mutation_y, mutation_z, mutation_text = [], [], [], []
    for i in mutation_positions:
        if 0 <= i < len(strand1_x):
            mutation_x.append((strand1_x[i] + strand2_x[i]) / 2)
            mutation_y.append(strand1_y[i])
            mutation_z.append((strand1_z[i] + strand2_z[i]) / 2)
            mutation_text.append(f"Mutation at position {i}")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter3d(
            x=strand1_x,
            y=strand1_y,
            z=strand1_z,
            mode='lines+markers',
            name='Strand 1',
            line=dict(color='#AAB4C3', width=3),
            marker=dict(size=5, color=strand1_color),
            text=strand1_text,
            hovertemplate='%{text}<extra></extra>'
        )
    )

    fig.add_trace(
        go.Scatter3d(
            x=strand2_x,
            y=strand2_y,
            z=strand2_z,
            mode='lines+markers',
            name='Strand 2',
            line=dict(color='#AAB4C3', width=3),
            marker=dict(size=5, color=strand2_color),
            text=strand2_text,
            hovertemplate='%{text}<extra></extra>'
        )
    )

    fig.add_trace(
        go.Scatter3d(
            x=bridge_x,
            y=bridge_y,
            z=bridge_z,
            mode='lines',
            name='Base pairs',
            line=dict(color='#7A7A7A', width=2),
            hoverinfo='skip'
        )
    )

    if mutation_x:
        fig.add_trace(
            go.Scatter3d(
                x=mutation_x,
                y=mutation_y,
                z=mutation_z,
                mode='markers',
                name='Mutations',
                marker=dict(size=8, color='#FF00FF', symbol='diamond'),
                text=mutation_text,
                hovertemplate='%{text}<extra></extra>'
            )
        )

    fig.update_layout(
        margin=dict(l=0, r=0, t=40, b=0),
        height=600,
        scene=dict(
            xaxis=dict(title='X', backgroundcolor='#F7FAFF', gridcolor='#DCE5F2'),
            yaxis=dict(title='Base index', backgroundcolor='#F7FAFF', gridcolor='#DCE5F2'),
            zaxis=dict(title='Z', backgroundcolor='#F7FAFF', gridcolor='#DCE5F2'),
            aspectmode='data',
            camera=dict(eye=dict(x=1.6, y=1.2, z=1.6))
        ),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='left', x=0),
        paper_bgcolor='#FFFFFF',
        plot_bgcolor='#FFFFFF'
    )

    return fig


def show_helix_in_streamlit(sequence: str, title: str = "DNA Double Helix", mutations: List[Tuple[int, str, str]] = None, use_3d: bool = False):
    """
    Display DNA helix in Streamlit app
    
    Args:
        sequence: DNA sequence
        title: Title to display
        mutations: List of mutations to highlight
        use_3d: If True, use 3D visualization (requires full browser width)
    """
    
    st.subheader(title)
    
    if use_3d and len(sequence) <= 100:
        # Use native Plotly 3D rendering for reliability in Streamlit.
        fig = generate_helix_plotly_figure(sequence, mutations)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": True})
    else:
        # Use simpler SVG
        svg = generate_simple_helix_svg(sequence, mutations)
        st.markdown(svg, unsafe_allow_html=True)
    
    # Legend
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("🔴 **A** = Adenine")
    with col2:
        st.markdown("🔵 **T** = Thymine")
    with col3:
        st.markdown("🟡 **G** = Guanine")
    with col4:
        st.markdown("🟢 **C** = Cytosine")
