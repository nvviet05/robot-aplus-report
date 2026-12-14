# Requested Gazebo/RViz screenshots for the integrated report

The report remains one team manuscript (\`main.tex\`). Do not use synthetic Gazebo screenshots.

1. **Gazebo overview of an Indoor or Narrow world**. Show the actual Robot Aplus chassis, walls/opening and static obstacles. Include the world name or SDF path used.
2. **RViz navigation overview**. Show the global occupancy map, robot footprint, global NavFn path, goal marker and robot pose in the same image. Include which planner profile was launched.
3. **RViz local costmap with LiDAR**. Enable the rolling local costmap and scan display; capture it while the robot is navigating. Note whether the screenshot is DWB, RPP or MPPI, and confirm the topic paths / TF frames.
4. **AMCL / localization evidence**. Capture the AMCL particle cloud (or an RViz TF visualization) on a known map. If you use SLAM instead, supply the SLAM mapping view and explicitly label it differently from AMCL.
5. **Optional only if actually executed**: matched before/after frames for a newly appearing obstacle, with the same start/goal and controller. A true behavior claim additionally needs timestamped scan, command and pose/contact logs. Two images alone do not prove success.

Capture without windows overlapping the scene, use native resolution, do not manually edit robot motion, and send the source/configuration revision or launch command used. The report will use short factual captions, with interpretation in the body text.

Until real captures are supplied, the manuscript contains only mathematical TikZ diagrams and the original recorded benchmark figures. It must not claim new Gazebo trials.
