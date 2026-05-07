from pptx import Presentation

prs1 = Presentation()
title_page =  prs1.slides.add_slide(prs1.slide_layouts[0])
title_page.shapes.title.text = "Hello World"
title_page.placeholders[1].text = "This is a simple Test"
prs1.slides.add_slide(prs1.slide_layouts[1])
prs1.save('ppt-example.pptx')
