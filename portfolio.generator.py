#!/usr/bin/env python3
"""
Portfolio Website Generator
Generates a beautiful, responsive HTML portfolio website from user input.
Usage: python portfolio_generator.py [--interactive] [--json data.json] [--output portfolio.html]
"""

import json
import argparse
import sys
from pathlib import Path
from datetime import datetime


# ─── HTML Template ────────────────────────────────────────────────────────────

def generate_html(data: dict) -> str:
    name        = data.get("name", "Your Name")
    tagline     = data.get("tagline", "Developer & Creator")
    about       = data.get("about", "")
    email       = data.get("email", "")
    github      = data.get("github", "")
    linkedin    = data.get("linkedin", "")
    twitter     = data.get("twitter", "")
    website     = data.get("website", "")
    skills      = data.get("skills", [])
    projects    = data.get("projects", [])
    experience  = data.get("experience", [])
    education   = data.get("education", [])
    theme_color = data.get("theme_color", "#6C63FF")
    font_choice = data.get("font", "Syne")

    initials = "".join(w[0].upper() for w in name.split()[:2]) if name else "YN"

    skills_html = ""
    for skill in skills:
        if isinstance(skill, dict):
            label = skill.get("name", "")
            level = skill.get("level", 80)
        else:
            label = str(skill)
            level = 80
        skills_html += f"""
        <div class="skill-item">
          <div class="skill-header">
            <span class="skill-name">{label}</span>
            <span class="skill-pct">{level}%</span>
          </div>
          <div class="skill-bar-bg">
            <div class="skill-bar-fill" style="width:{level}%" data-width="{level}%"></div>
          </div>
        </div>"""

    projects_html = ""
    for p in projects:
        title       = p.get("title", "Untitled")
        desc        = p.get("description", "")
        tech_list   = p.get("tech", [])
        link        = p.get("link", "")
        github_link = p.get("github", "")
        tech_badges = "".join(f'<span class="tech-badge">{t}</span>' for t in tech_list)
        link_btns   = ""
        if link:
            link_btns += f'<a href="{link}" target="_blank" class="proj-btn proj-btn-primary">Live Demo ↗</a>'
        if github_link:
            link_btns += f'<a href="{github_link}" target="_blank" class="proj-btn proj-btn-ghost">GitHub ↗</a>'
        projects_html += f"""
        <div class="project-card">
          <div class="project-card-inner">
            <h3 class="project-title">{title}</h3>
            <p class="project-desc">{desc}</p>
            <div class="tech-list">{tech_badges}</div>
            <div class="proj-links">{link_btns}</div>
          </div>
        </div>"""

    experience_html = ""
    for exp in experience:
        role     = exp.get("role", "")
        company  = exp.get("company", "")
        duration = exp.get("duration", "")
        desc     = exp.get("description", "")
        experience_html += f"""
        <div class="timeline-item">
          <div class="timeline-dot"></div>
          <div class="timeline-content">
            <div class="timeline-header">
              <span class="timeline-role">{role}</span>
              <span class="timeline-duration">{duration}</span>
            </div>
            <div class="timeline-company">{company}</div>
            <p class="timeline-desc">{desc}</p>
          </div>
        </div>"""

    education_html = ""
    for edu in education:
        degree   = edu.get("degree", "")
        school   = edu.get("school", "")
        year     = edu.get("year", "")
        edu_desc = edu.get("description", "")
        education_html += f"""
        <div class="timeline-item">
          <div class="timeline-dot"></div>
          <div class="timeline-content">
            <div class="timeline-header">
              <span class="timeline-role">{degree}</span>
              <span class="timeline-duration">{year}</span>
            </div>
            <div class="timeline-company">{school}</div>
            <p class="timeline-desc">{edu_desc}</p>
          </div>
        </div>"""

    social_links = ""
    socials = [
        ("✉", email, f"mailto:{email}"),
        ("⌥", github, f"https://github.com/{github}"),
        ("in", linkedin, f"https://linkedin.com/in/{linkedin}"),
        ("𝕏", twitter, f"https://twitter.com/{twitter}"),
        ("↗", website, website),
    ]
    for icon, value, href in socials:
        if value:
            social_links += f'<a href="{href}" target="_blank" class="social-link" aria-label="{value}">{icon}</a>'

    year_now = datetime.now().year

    # Compute slightly darker shade for gradient
    def hex_darken(hex_color: str, factor: float = 0.75) -> str:
        hex_color = hex_color.lstrip("#")
        r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
        r, g, b = int(r * factor), int(g * factor), int(b * factor)
        return f"#{r:02x}{g:02x}{b:02x}"

    accent2 = hex_darken(theme_color, 0.78)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{name} — Portfolio</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family={font_choice.replace(' ', '+')}:wght@400;600;700;800&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    :root {{
      --accent:   {theme_color};
      --accent2:  {accent2};
      --bg:       #0d0d12;
      --bg2:      #14141c;
      --bg3:      #1c1c28;
      --text:     #e8e8f0;
      --text2:    #9999b3;
      --border:   rgba(255,255,255,0.07);
      --font:     '{font_choice}', sans-serif;
      --mono:     'DM Mono', monospace;
      --radius:   12px;
      --radius-lg:20px;
    }}

    html {{ scroll-behavior: smooth; }}

    body {{
      font-family: var(--font);
      background: var(--bg);
      color: var(--text);
      line-height: 1.7;
      overflow-x: hidden;
    }}

    /* ── Scrollbar ── */
    ::-webkit-scrollbar {{ width: 6px; }}
    ::-webkit-scrollbar-track {{ background: var(--bg); }}
    ::-webkit-scrollbar-thumb {{ background: var(--accent); border-radius: 3px; }}

    /* ── Nav ── */
    nav {{
      position: fixed; top: 0; left: 0; right: 0; z-index: 100;
      display: flex; align-items: center; justify-content: space-between;
      padding: 1rem 2.5rem;
      background: rgba(13,13,18,0.85);
      backdrop-filter: blur(16px);
      border-bottom: 1px solid var(--border);
    }}
    .nav-logo {{
      font-size: 1.1rem; font-weight: 700; color: var(--accent);
      text-decoration: none; letter-spacing: -0.03em;
    }}
    .nav-links {{ display: flex; gap: 2rem; }}
    .nav-links a {{
      color: var(--text2); text-decoration: none; font-size: 0.875rem;
      font-weight: 500; transition: color 0.2s;
    }}
    .nav-links a:hover {{ color: var(--accent); }}

    /* ── Hero ── */
    #hero {{
      min-height: 100vh;
      display: flex; align-items: center; justify-content: center;
      text-align: center;
      padding: 6rem 2rem 4rem;
      position: relative;
      overflow: hidden;
    }}
    .hero-glow {{
      position: absolute; width: 700px; height: 700px;
      border-radius: 50%;
      background: radial-gradient(circle, {theme_color}22 0%, transparent 70%);
      top: 50%; left: 50%; transform: translate(-50%, -50%);
      pointer-events: none;
    }}
    .hero-inner {{ position: relative; max-width: 700px; }}
    .hero-avatar {{
      width: 96px; height: 96px; border-radius: 50%;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      display: flex; align-items: center; justify-content: center;
      font-size: 2rem; font-weight: 800; color: #fff;
      margin: 0 auto 2rem;
      box-shadow: 0 0 40px {theme_color}55;
      animation: float 4s ease-in-out infinite;
    }}
    @keyframes float {{
      0%, 100% {{ transform: translateY(0); }}
      50%       {{ transform: translateY(-10px); }}
    }}
    .hero-greeting {{
      font-size: 0.95rem; font-weight: 600; color: var(--accent);
      letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 1rem;
      font-family: var(--mono);
    }}
    h1.hero-name {{
      font-size: clamp(2.8rem, 6vw, 5rem);
      font-weight: 800; letter-spacing: -0.04em; line-height: 1.1;
      margin-bottom: 1rem;
      background: linear-gradient(135deg, var(--text) 40%, var(--accent));
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      background-clip: text;
    }}
    .hero-tagline {{
      font-size: 1.2rem; color: var(--text2); margin-bottom: 2.5rem;
      font-weight: 400;
    }}
    .hero-cta {{ display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap; }}
    .btn {{
      display: inline-flex; align-items: center; gap: 0.4rem;
      padding: 0.75rem 1.75rem; border-radius: 100px;
      font-family: var(--font); font-size: 0.9rem; font-weight: 600;
      text-decoration: none; cursor: pointer; border: none;
      transition: transform 0.2s, box-shadow 0.2s;
    }}
    .btn:hover {{ transform: translateY(-2px); }}
    .btn-primary {{
      background: var(--accent); color: #fff;
      box-shadow: 0 4px 24px {theme_color}55;
    }}
    .btn-primary:hover {{ box-shadow: 0 8px 32px {theme_color}88; }}
    .btn-ghost {{
      background: transparent; color: var(--text);
      border: 1px solid var(--border);
    }}
    .btn-ghost:hover {{ border-color: var(--accent); color: var(--accent); }}

    /* ── Section ── */
    section {{
      padding: 6rem 2rem;
      max-width: 1100px; margin: 0 auto;
    }}
    .section-label {{
      font-family: var(--mono); font-size: 0.8rem; color: var(--accent);
      letter-spacing: 0.14em; text-transform: uppercase; margin-bottom: 0.6rem;
    }}
    .section-title {{
      font-size: clamp(1.8rem, 3vw, 2.5rem);
      font-weight: 800; letter-spacing: -0.03em; margin-bottom: 3rem;
    }}

    /* ── About ── */
    #about-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: center; }}
    @media (max-width: 700px) {{ #about-grid {{ grid-template-columns: 1fr; }} }}
    .about-text {{ font-size: 1.05rem; color: var(--text2); line-height: 1.85; }}
    .about-text p + p {{ margin-top: 1rem; }}
    .social-row {{ display: flex; gap: 0.75rem; margin-top: 2rem; flex-wrap: wrap; }}
    .social-link {{
      width: 42px; height: 42px; border-radius: 50%;
      border: 1px solid var(--border);
      display: flex; align-items: center; justify-content: center;
      color: var(--text2); text-decoration: none; font-size: 0.85rem;
      font-weight: 700; font-family: var(--mono);
      transition: border-color 0.2s, color 0.2s, transform 0.2s;
    }}
    .social-link:hover {{ border-color: var(--accent); color: var(--accent); transform: scale(1.1); }}

    /* ── Skills ── */
    .skills-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; }}
    @media (max-width: 600px) {{ .skills-grid {{ grid-template-columns: 1fr; }} }}
    .skill-item {{
      background: var(--bg2); border-radius: var(--radius);
      padding: 1.25rem 1.5rem;
      border: 1px solid var(--border);
    }}
    .skill-header {{ display: flex; justify-content: space-between; margin-bottom: 0.75rem; }}
    .skill-name {{ font-weight: 600; font-size: 0.95rem; }}
    .skill-pct {{ font-family: var(--mono); font-size: 0.8rem; color: var(--accent); }}
    .skill-bar-bg {{ height: 4px; background: var(--bg3); border-radius: 2px; overflow: hidden; }}
    .skill-bar-fill {{
      height: 100%; width: 0;
      background: linear-gradient(90deg, var(--accent), var(--accent2));
      border-radius: 2px; transition: width 1.2s cubic-bezier(0.4,0,0.2,1);
    }}

    /* ── Projects ── */
    .projects-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 1.5rem;
    }}
    .project-card {{
      background: var(--bg2); border-radius: var(--radius-lg);
      border: 1px solid var(--border);
      overflow: hidden; transition: border-color 0.25s, transform 0.25s;
    }}
    .project-card:hover {{
      border-color: var(--accent);
      transform: translateY(-4px);
    }}
    .project-card-inner {{ padding: 1.75rem; }}
    .project-title {{ font-size: 1.1rem; font-weight: 700; margin-bottom: 0.6rem; }}
    .project-desc {{ font-size: 0.9rem; color: var(--text2); margin-bottom: 1.25rem; line-height: 1.6; }}
    .tech-list {{ display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 1.5rem; }}
    .tech-badge {{
      font-family: var(--mono); font-size: 0.72rem;
      background: var(--bg3); color: var(--accent);
      border: 1px solid {theme_color}44;
      padding: 0.2rem 0.65rem; border-radius: 100px;
    }}
    .proj-links {{ display: flex; gap: 0.75rem; flex-wrap: wrap; }}
    .proj-btn {{
      font-size: 0.82rem; font-weight: 600; padding: 0.45rem 1rem;
      border-radius: 100px; text-decoration: none; transition: all 0.2s;
    }}
    .proj-btn-primary {{ background: var(--accent); color: #fff; }}
    .proj-btn-primary:hover {{ opacity: 0.85; }}
    .proj-btn-ghost {{ border: 1px solid var(--border); color: var(--text2); }}
    .proj-btn-ghost:hover {{ border-color: var(--accent); color: var(--accent); }}

    /* ── Timeline ── */
    .timeline {{ position: relative; padding-left: 2rem; }}
    .timeline::before {{
      content: ''; position: absolute; left: 7px; top: 6px;
      width: 2px; bottom: 0;
      background: linear-gradient(to bottom, var(--accent), transparent);
    }}
    .timeline-item {{ position: relative; margin-bottom: 2.5rem; }}
    .timeline-dot {{
      position: absolute; left: -2rem; top: 6px;
      width: 14px; height: 14px; border-radius: 50%;
      background: var(--accent);
      box-shadow: 0 0 12px {theme_color}88;
    }}
    .timeline-header {{
      display: flex; justify-content: space-between;
      flex-wrap: wrap; gap: 0.25rem; margin-bottom: 0.2rem;
    }}
    .timeline-role {{ font-weight: 700; font-size: 1rem; }}
    .timeline-duration {{ font-family: var(--mono); font-size: 0.8rem; color: var(--accent); }}
    .timeline-company {{ font-size: 0.9rem; color: var(--text2); margin-bottom: 0.5rem; }}
    .timeline-desc {{ font-size: 0.9rem; color: var(--text2); line-height: 1.65; }}

    /* ── Contact ── */
    #contact {{ text-align: center; }}
    .contact-email {{
      font-size: clamp(1.2rem, 3vw, 1.8rem);
      font-weight: 700; color: var(--accent);
      text-decoration: none; letter-spacing: -0.02em;
      border-bottom: 2px solid {theme_color}44;
      padding-bottom: 0.2rem; transition: border-color 0.2s;
    }}
    .contact-email:hover {{ border-color: var(--accent); }}

    /* ── Footer ── */
    footer {{
      border-top: 1px solid var(--border);
      padding: 2rem; text-align: center;
      color: var(--text2); font-size: 0.82rem; font-family: var(--mono);
    }}

    /* ── Reveal animation ── */
    .reveal {{
      opacity: 0; transform: translateY(28px);
      transition: opacity 0.65s ease, transform 0.65s ease;
    }}
    .reveal.visible {{ opacity: 1; transform: translateY(0); }}
  </style>
</head>
<body>

<!-- Navigation -->
<nav>
  <a href="#hero" class="nav-logo">{initials}</a>
  <div class="nav-links">
    <a href="#about">About</a>
    {'<a href="#skills">Skills</a>' if skills else ''}
    {'<a href="#projects">Projects</a>' if projects else ''}
    {'<a href="#experience">Experience</a>' if experience else ''}
    <a href="#contact">Contact</a>
  </div>
</nav>

<!-- Hero -->
<section id="hero">
  <div class="hero-glow"></div>
  <div class="hero-inner">
    <div class="hero-avatar">{initials}</div>
    <p class="hero-greeting">Hello, World 👋</p>
    <h1 class="hero-name">{name}</h1>
    <p class="hero-tagline">{tagline}</p>
    <div class="hero-cta">
      <a href="#projects" class="btn btn-primary">View My Work</a>
      <a href="#contact" class="btn btn-ghost">Get In Touch</a>
    </div>
  </div>
</section>

<!-- About -->
<section id="about">
  <div class="reveal">
    <p class="section-label">// about me</p>
    <h2 class="section-title">Who I Am</h2>
    <div id="about-grid">
      <div class="about-text">
        {''.join(f'<p>{para}</p>' for para in about.split('\\n') if para.strip())}
        <div class="social-row">{social_links}</div>
      </div>
      <div style="background:var(--bg2);border-radius:var(--radius-lg);border:1px solid var(--border);padding:2rem;display:flex;flex-direction:column;gap:1rem;">
        {'<p style="color:var(--text2);font-size:0.85rem;font-family:var(--mono)">Quick Stats</p>' if skills else ''}
        {''.join(f'<div style="display:flex;justify-content:space-between;padding:0.6rem 0;border-bottom:1px solid var(--border)"><span style="font-size:0.9rem;color:var(--text2)">{s.get("name","") if isinstance(s,dict) else s}</span><span style="font-family:var(--mono);font-size:0.8rem;color:var(--accent)">{str(s.get("level",""))+"%" if isinstance(s,dict) and s.get("level") else "✓"}</span></div>' for s in skills[:5]) if skills else '<p style="color:var(--text2);font-size:0.9rem">Building things that matter.</p>'}
      </div>
    </div>
  </div>
</section>

{'<!-- Skills --><section id="skills"><div class="reveal"><p class="section-label">// skills</p><h2 class="section-title">What I Know</h2><div class="skills-grid">'+skills_html+'</div></div></section>' if skills else ''}

{'<!-- Projects --><section id="projects"><div class="reveal"><p class="section-label">// projects</p><h2 class="section-title">Things I\'ve Built</h2><div class="projects-grid">'+projects_html+'</div></div></section>' if projects else ''}

{'<!-- Experience --><section id="experience"><div class="reveal"><p class="section-label">// experience</p><h2 class="section-title">Where I\'ve Worked</h2><div class="timeline">'+experience_html+'</div></div></section>' if experience else ''}

{'<!-- Education --><section id="education"><div class="reveal"><p class="section-label">// education</p><h2 class="section-title">My Learning Path</h2><div class="timeline">'+education_html+'</div></div></section>' if education else ''}

<!-- Contact -->
<section id="contact">
  <div class="reveal">
    <p class="section-label">// contact</p>
    <h2 class="section-title">Let's Talk</h2>
    <p style="color:var(--text2);max-width:500px;margin:0 auto 2.5rem;">
      I'm always open to new opportunities, collaborations, or just a friendly chat.
    </p>
    {'<a href="mailto:'+email+'" class="contact-email">'+email+'</a>' if email else ''}
    <div class="social-row" style="justify-content:center;margin-top:2rem;">{social_links}</div>
  </div>
</section>

<footer>
  <p>Built with Python Portfolio Generator &middot; &copy; {year_now} {name}</p>
</footer>

<script>
  const observer = new IntersectionObserver((entries) => {{
    entries.forEach(e => {{
      if (e.isIntersecting) {{
        e.target.classList.add('visible');
        // Animate skill bars
        e.target.querySelectorAll('.skill-bar-fill').forEach(bar => {{
          bar.style.width = bar.dataset.width;
        }});
      }}
    }});
  }}, {{ threshold: 0.15 }});
  document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
</script>
</body>
</html>"""


# ─── Interactive CLI ───────────────────────────────────────────────────────────

def prompt(msg: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    val = input(f"  {msg}{suffix}: ").strip()
    return val or default


def prompt_list(msg: str) -> list:
    print(f"  {msg} (empty line to stop):")
    items = []
    while True:
        val = input("    > ").strip()
        if not val:
            break
        items.append(val)
    return items


def collect_skills() -> list:
    print("\n  Skills (empty name to stop):")
    skills = []
    while True:
        name = input("    Skill name: ").strip()
        if not name:
            break
        level_str = input(f"    Level for '{name}' (0–100) [80]: ").strip()
        try:
            level = int(level_str)
        except ValueError:
            level = 80
        skills.append({"name": name, "level": level})
    return skills


def collect_projects() -> list:
    print("\n  Projects (empty title to stop):")
    projects = []
    while True:
        title = input("    Project title: ").strip()
        if not title:
            break
        desc   = input("    Description: ").strip()
        tech   = input("    Tech stack (comma-separated): ").strip()
        link   = input("    Live URL (optional): ").strip()
        github = input("    GitHub URL (optional): ").strip()
        projects.append({
            "title": title,
            "description": desc,
            "tech": [t.strip() for t in tech.split(",") if t.strip()],
            "link": link,
            "github": github,
        })
    return projects


def collect_experience() -> list:
    print("\n  Work Experience (empty role to stop):")
    exp = []
    while True:
        role = input("    Job title / Role: ").strip()
        if not role:
            break
        company  = input("    Company: ").strip()
        duration = input("    Duration (e.g. 2022–Present): ").strip()
        desc     = input("    Description: ").strip()
        exp.append({"role": role, "company": company, "duration": duration, "description": desc})
    return exp


def collect_education() -> list:
    print("\n  Education (empty degree to stop):")
    edu = []
    while True:
        degree = input("    Degree: ").strip()
        if not degree:
            break
        school = input("    School: ").strip()
        year   = input("    Year (e.g. 2018–2022): ").strip()
        desc   = input("    Description (optional): ").strip()
        edu.append({"degree": degree, "school": school, "year": year, "description": desc})
    return edu


def run_interactive() -> dict:
    print("\n" + "═" * 60)
    print("  ✦  PORTFOLIO WEBSITE GENERATOR")
    print("═" * 60 + "\n")

    print("── Personal Info ─────────────────────────────────────────")
    data = {
        "name":        prompt("Full name", "Alex Doe"),
        "tagline":     prompt("Tagline / subtitle", "Full-Stack Developer & Open Source Enthusiast"),
        "about":       prompt("About me (short bio)"),
        "email":       prompt("Email"),
        "github":      prompt("GitHub username"),
        "linkedin":    prompt("LinkedIn username"),
        "twitter":     prompt("Twitter / X handle"),
        "website":     prompt("Personal website URL"),
    }

    print("\n── Theme ─────────────────────────────────────────────────")
    theme_color = prompt("Accent color (hex)", "#6C63FF")
    font_choice = prompt("Google Font name", "Syne")
    data["theme_color"] = theme_color if theme_color.startswith("#") else "#6C63FF"
    data["font"] = font_choice

    data["skills"]     = collect_skills()
    data["projects"]   = collect_projects()
    data["experience"] = collect_experience()
    data["education"]  = collect_education()

    return data


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Generate a beautiful HTML portfolio website from your data."
    )
    parser.add_argument("--interactive", "-i", action="store_true",
                        help="Run interactive prompt to collect your information")
    parser.add_argument("--json", "-j", type=str, metavar="FILE",
                        help="Load portfolio data from a JSON file")
    parser.add_argument("--output", "-o", type=str, default="portfolio.html",
                        help="Output HTML file (default: portfolio.html)")
    parser.add_argument("--dump-sample", action="store_true",
                        help="Write a sample JSON file (sample_portfolio.json) and exit")
    args = parser.parse_args()

    # ── Sample dump ──
    if args.dump_sample:
        sample = {
            "name": "Alex Chen",
            "tagline": "Full-Stack Developer & Open Source Enthusiast",
            "about": "I'm a passionate developer with 5+ years of experience building web applications.\nI love clean code, elegant solutions, and continuous learning.",
            "email": "alex@example.com",
            "github": "alexchen",
            "linkedin": "alex-chen",
            "twitter": "alexcodes",
            "website": "https://alexchen.dev",
            "theme_color": "#6C63FF",
            "font": "Syne",
            "skills": [
                {"name": "Python", "level": 92},
                {"name": "React / Next.js", "level": 85},
                {"name": "TypeScript", "level": 80},
                {"name": "PostgreSQL", "level": 75},
                {"name": "Docker & DevOps", "level": 70},
                {"name": "FastAPI", "level": 88},
            ],
            "projects": [
                {
                    "title": "CodeCollab",
                    "description": "Real-time collaborative code editor with syntax highlighting and video chat.",
                    "tech": ["React", "Node.js", "WebSockets", "Monaco Editor"],
                    "link": "https://codecollab.app",
                    "github": "https://github.com/alexchen/codecollab",
                },
                {
                    "title": "ML Dashboard",
                    "description": "Visualization platform for machine learning experiment tracking and model comparison.",
                    "tech": ["Python", "FastAPI", "React", "Plotly"],
                    "github": "https://github.com/alexchen/ml-dashboard",
                    "link": "",
                },
            ],
            "experience": [
                {
                    "role": "Senior Software Engineer",
                    "company": "TechCorp Inc.",
                    "duration": "2022 – Present",
                    "description": "Led backend architecture for a platform serving 500K+ daily active users.",
                },
                {
                    "role": "Software Engineer",
                    "company": "StartupXYZ",
                    "duration": "2020 – 2022",
                    "description": "Built full-stack features and improved API performance by 40%.",
                },
            ],
            "education": [
                {
                    "degree": "B.S. Computer Science",
                    "school": "State University",
                    "year": "2016 – 2020",
                    "description": "Graduated with honors. Focus on algorithms and distributed systems.",
                }
            ],
        }
        out_path = Path("sample_portfolio.json")
        out_path.write_text(json.dumps(sample, indent=2))
        print(f"✅  Sample data written to: {out_path.resolve()}")
        print("    Edit it, then run:  python portfolio_generator.py --json sample_portfolio.json")
        sys.exit(0)

    # ── Load data ──
    if args.json:
        json_path = Path(args.json)
        if not json_path.exists():
            print(f"❌  File not found: {args.json}")
            sys.exit(1)
        data = json.loads(json_path.read_text(encoding="utf-8"))
    elif args.interactive:
        data = run_interactive()
    else:
        # Default: use sample data so first run always produces a real portfolio
        print("ℹ️  No input specified — generating a sample portfolio.")
        print("    Use --interactive or --json your_data.json for your own data.\n")
        data = {
            "name": "Alex Chen",
            "tagline": "Full-Stack Developer & Creative Technologist",
            "about": "Passionate about building fast, beautiful web experiences.\nI turn complex problems into elegant solutions and love open-source collaboration.",
            "email": "alex@example.com",
            "github": "alexchen",
            "linkedin": "alex-chen",
            "theme_color": "#6C63FF",
            "font": "Syne",
            "skills": [
                {"name": "Python", "level": 92},
                {"name": "React", "level": 85},
                {"name": "TypeScript", "level": 80},
                {"name": "FastAPI", "level": 88},
                {"name": "PostgreSQL", "level": 75},
                {"name": "Docker", "level": 70},
            ],
            "projects": [
                {
                    "title": "CodeCollab",
                    "description": "Real-time collaborative code editor with syntax highlighting and video chat.",
                    "tech": ["React", "Node.js", "WebSockets"],
                    "link": "https://example.com",
                    "github": "https://github.com/example/codecollab",
                },
                {
                    "title": "ML Dashboard",
                    "description": "Visualization platform for machine learning experiment tracking.",
                    "tech": ["Python", "FastAPI", "Plotly"],
                    "github": "https://github.com/example/ml-dashboard",
                    "link": "",
                },
            ],
            "experience": [
                {
                    "role": "Senior Software Engineer",
                    "company": "TechCorp Inc.",
                    "duration": "2022 – Present",
                    "description": "Led backend architecture for a platform serving 500K+ daily active users.",
                }
            ],
            "education": [
                {
                    "degree": "B.S. Computer Science",
                    "school": "State University",
                    "year": "2016 – 2020",
                    "description": "Graduated with honors. Focus on algorithms and distributed systems.",
                }
            ],
        }

    # ── Generate ──
    html = generate_html(data)
    out_path = Path(args.output)
    out_path.write_text(html, encoding="utf-8")
    print(f"\n✅  Portfolio generated: {out_path.resolve()}")
    print(f"    Size: {len(html):,} characters")
    print("\n    Open the file in any browser to view your portfolio.")
    print("    Deploy it to GitHub Pages, Netlify, or Vercel for free hosting.\n")


if __name__ == "__main__":
    main()