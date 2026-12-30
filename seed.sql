INSERT INTO sources (name, url, source_type) VALUES
('IEEE Spectrum', 'https://spectrum.ieee.org/rss', 'rss'),
('Hackaday', 'https://hackaday.com/feed/', 'rss'),
('Ars Technica', 'https://arstechnica.com/feed/', 'rss'),
('TechCrunch', 'https://techcrunch.com/feed/', 'rss'),
('SpaceX', 'https://www.spacex.com/updates/rss', 'rss'),
('3D Printing Industry', 'https://3dprintingindustry.com/feed/', 'rss'),
('The Drive - War Zone', 'https://www.thedrive.com/the-war-zone/rss', 'rss'),
('DefenseScoop', 'https://defensescoop.com/feed/', 'rss'),
('Interesting Engineering', 'https://interestingengineering.com/feed', 'rss');

-- Tier 1 X user (new tweets only, max 5)
INSERT INTO x_users (username, tier) VALUES
('PalmerLuckey', 1);
