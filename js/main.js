document.addEventListener('DOMContentLoaded', () => {
    // 1. Mobile Menu Toggle
    const menuBtn = document.querySelector('.mobile-menu-btn');
    const navLinks = document.querySelector('.nav-links');

    if (menuBtn) {
        menuBtn.addEventListener('click', () => {
            navLinks.classList.toggle('active');
            const icon = menuBtn.querySelector('i');
            if (navLinks.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-times');
            } else {
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });
    }

    // 2. Sticky Navbar & Scroll effect
    const navbar = document.querySelector('.navbar');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.style.boxShadow = '0 4px 10px rgba(0,0,0,0.1)';
            navbar.style.padding = '0.5rem 0';
        } else {
            navbar.style.boxShadow = 'var(--shadow-sm)';
            navbar.style.padding = '1rem 0';
        }
    });

    // 3. Load Packages dynamically from JSON
    const packagesContainer = document.getElementById('packages-container');
    
    if (packagesContainer) {
        const staticData = [
            {
                "id": 1,
                "title": "باقة المالديف الفاخرة",
                "image": "https://images.unsplash.com/photo-1514282401047-d79a71a590e8?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "duration": "7 أيام / 6 ليالي",
                "price": "ابتداءً من 8,500 ريال",
                "features": [
                    "إقامة في منتجع 5 نجوم (فيلا فوق الماء)",
                    "تذاكر الطيران ذهاب وعودة",
                    "استقبال وتوديع من المطار",
                    "وجبتي إفطار وعشاء يومياً",
                    "رحلة بحرية مجانية"
                ],
                "whatsapp_msg": "مرحباً، أريد الاستفسار عن باقة المالديف الفاخرة"
            },
            {
                "id": 2,
                "title": "سحر اسطنبول وطرابزون",
                "image": "https://images.unsplash.com/photo-1527838832700-5059252407fa?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "duration": "10 أيام / 9 ليالي",
                "price": "ابتداءً من 4,200 ريال",
                "features": [
                    "إقامة في فنادق 4 و 5 نجوم",
                    "تذاكر الطيران الدولي والداخلي",
                    "جولات سياحية يومية مع مرشد",
                    "وجبة الإفطار يومياً",
                    "تنقلات بسيارة خاصة"
                ],
                "whatsapp_msg": "مرحباً، أريد الاستفسار عن باقة سحر اسطنبول وطرابزون"
            },
            {
                "id": 3,
                "title": "استكشاف دبي العصرية",
                "image": "https://images.unsplash.com/photo-1512453979798-5ea266f8880c?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80",
                "duration": "5 أيام / 4 ليالي",
                "price": "ابتداءً من 2,800 ريال",
                "features": [
                    "إقامة في فندق 5 نجوم بالقرب من داون تاون",
                    "تذاكر الطيران ذهاب وعودة",
                    "تذاكر دخول برج خليفة والقرية العالمية",
                    "رحلة سفاري في الصحراء مع عشاء",
                    "استقبال وتوديع"
                ],
                "whatsapp_msg": "مرحباً، أريد الاستفسار عن باقة استكشاف دبي العصرية"
            }
        ];

        const renderPackages = (data) => {
            packagesContainer.innerHTML = '';
            data.forEach(pkg => {
                const featuresList = pkg.features.map(f => `<li><i class="fa-solid fa-check"></i> ${f}</li>`).join('');
                
                const card = document.createElement('div');
                card.className = 'package-card';
                card.innerHTML = `
                    <img src="${pkg.image}" alt="${pkg.title}" class="package-img">
                    <div class="package-content">
                        <div class="package-header">
                            <h3>${pkg.title}</h3>
                            <span class="package-duration"><i class="fa-regular fa-clock"></i> ${pkg.duration}</span>
                        </div>
                        <div class="package-price">${pkg.price}</div>
                        <ul class="package-features">
                            ${featuresList}
                        </ul>
                        <a href="https://wa.me/966503563555?text=${encodeURIComponent(pkg.whatsapp_msg)}" target="_blank" class="btn btn-whatsapp" style="width: 100%;">
                            <i class="fa-brands fa-whatsapp"></i> احجز عبر الواتساب
                        </a>
                    </div>
                `;
                packagesContainer.appendChild(card);
            });
        };

        fetch('data/packages.json')
            .then(response => {
                if (!response.ok) throw new Error('Network error');
                return response.json();
            })
            .then(renderPackages)
            .catch(error => {
                console.warn('Falling back to static data due to fetch error (likely CORS):', error);
                renderPackages(staticData);
            });
    }

    // 4. Load Blogs dynamically from JSON
    const blogsContainer = document.getElementById('blogs-container');
    const singleBlogContent = document.getElementById('single-blog-content');
    const loadingBlog = document.getElementById('loading-blog');
    const errorBlog = document.getElementById('error-blog');

    if (blogsContainer || singleBlogContent) {
        fetch('data/blogs.json')
            .then(response => {
                if (!response.ok) throw new Error('Network error');
                return response.json();
            })
            .then(data => {
                // If we are on blogs.html (List of blogs)
                if (blogsContainer) {
                    blogsContainer.innerHTML = '';
                    data.forEach(blog => {
                        const card = document.createElement('a');
                        card.href = `blog-post.html?id=${blog.id}`;
                        card.className = 'blog-card';
                        card.style.textDecoration = 'none';
                        card.innerHTML = `
                            <img src="${blog.image}" alt="${blog.title}" class="blog-img">
                            <div class="blog-content">
                                <div class="blog-meta">
                                    <span><i class="fa-regular fa-calendar"></i> ${blog.date}</span>
                                    <span><i class="fa-solid fa-user"></i> ${blog.author}</span>
                                </div>
                                <h3 class="blog-title">${blog.title}</h3>
                                <p class="blog-excerpt">${blog.excerpt}</p>
                                <span class="read-more">اقرأ المزيد <i class="fa-solid fa-arrow-left"></i></span>
                            </div>
                        `;
                        blogsContainer.appendChild(card);
                    });
                }

                // If we are on blog-post.html (Single Blog Post)
                if (singleBlogContent) {
                    const urlParams = new URLSearchParams(window.location.search);
                    const blogId = parseInt(urlParams.get('id'));
                    const blog = data.find(b => b.id === blogId);

                    loadingBlog.style.display = 'none';

                    if (blog) {
                        const pageTitle = `${blog.title} | ركاب للسفر`;
                        const pageUrl = window.location.href;
                        const pageImage = new URL(blog.image, window.location.origin).href;

                        document.getElementById('b-title').textContent = blog.title;
                        document.getElementById('b-date').textContent = blog.date;
                        document.getElementById('b-author').textContent = blog.author;
                        document.getElementById('b-image').src = blog.image;
                        document.getElementById('b-image').alt = blog.title;
                        document.getElementById('b-content').innerHTML = blog.content;
                        
                        // SEO Meta Tags Update
                        document.title = pageTitle;
                        if (document.getElementById('page-title')) document.getElementById('page-title').textContent = pageTitle;
                        if (document.getElementById('meta-desc')) document.getElementById('meta-desc').setAttribute('content', blog.excerpt);
                        if (document.getElementById('meta-canonical')) document.getElementById('meta-canonical').setAttribute('href', pageUrl);
                        
                        if (document.getElementById('og-title')) document.getElementById('og-title').setAttribute('content', pageTitle);
                        if (document.getElementById('og-desc')) document.getElementById('og-desc').setAttribute('content', blog.excerpt);
                        if (document.getElementById('og-image')) document.getElementById('og-image').setAttribute('content', pageImage);
                        if (document.getElementById('og-url')) document.getElementById('og-url').setAttribute('content', pageUrl);
                        
                        if (document.getElementById('tw-title')) document.getElementById('tw-title').setAttribute('content', pageTitle);
                        if (document.getElementById('tw-desc')) document.getElementById('tw-desc').setAttribute('content', blog.excerpt);
                        if (document.getElementById('tw-image')) document.getElementById('tw-image').setAttribute('content', pageImage);

                        // JSON-LD Schema
                        const schema = {
                            "@context": "https://schema.org",
                            "@type": "BlogPosting",
                            "mainEntityOfPage": {
                                "@type": "WebPage",
                                "@id": pageUrl
                            },
                            "headline": blog.title,
                            "description": blog.excerpt,
                            "image": pageImage,
                            "author": {
                                "@type": "Organization",
                                "name": blog.author
                            },
                            "publisher": {
                                "@type": "Organization",
                                "name": "ركاب للسفر",
                                "logo": {
                                    "@type": "ImageObject",
                                    "url": new URL("Logo-REKAB-removebg-preview.png", window.location.origin).href
                                }
                            },
                            "datePublished": new Date().toISOString() // Assuming current date for simplicity or parse blog.date if structured
                        };
                        const script = document.createElement('script');
                        script.type = "application/ld+json";
                        script.text = JSON.stringify(schema);
                        document.head.appendChild(script);

                        singleBlogContent.style.display = 'block';
                    } else {
                        errorBlog.style.display = 'block';
                    }
                }
            })
            .catch(error => {
                console.error('Error loading blogs:', error);
                if (blogsContainer) blogsContainer.innerHTML = '<p style="text-align: center; color: red;">عذراً، حدث خطأ أثناء تحميل المقالات.</p>';
                if (loadingBlog) loadingBlog.style.display = 'none';
                if (errorBlog) errorBlog.style.display = 'block';
            });
    }
});
