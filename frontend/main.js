import './style.css'

const API_URL = 'http://localhost:8000';

document.addEventListener('DOMContentLoaded', () => {
    // Nav Elements
    const navTool = document.getElementById('nav-tool');
    const navGen = document.getElementById('nav-gen');
    const navDocs = document.getElementById('nav-docs');

    // Views
    const toolView = document.getElementById('tool-view');
    const genView = document.getElementById('gen-view');
    const docsView = document.getElementById('docs-view');
    const viewTitle = document.getElementById('view-title');

    // Tool Elements
    const btnValidate = document.getElementById('btn-validate');
    const btnSave = document.getElementById('btn-save');
    const btnExport = document.getElementById('btn-export');
    const btnClear = document.getElementById('btn-clear');
    const sclInput = document.getElementById('scl-input');
    const validationOutput = document.getElementById('validation-output');
    const programList = document.getElementById('program-list');
    const saveStatus = document.getElementById('save-status');

    // Generator Elements
    const btnGenerate = document.getElementById('btn-generate');
    const docsContent = document.getElementById('docs-content');

    // Init
    loadPrograms();

    // -- NAVIGATION LOGIC --
    const switchView = (activeNav, view, title) => {
        [navTool, navGen, navDocs].forEach(n => n.classList.remove('active'));
        [toolView, genView, docsView].forEach(v => v.style.display = 'none');

        activeNav.classList.add('active');
        view.style.display = view === toolView ? 'grid' : 'block';
        viewTitle.innerText = title;
    };

    navTool.onclick = () => switchView(navTool, toolView, 'ESTACIÓN_DE_ANÁLISIS_SCL');
    navGen.onclick = () => switchView(navGen, genView, 'SINTETIZADOR_DE_ESTRUCTURAS');
    navDocs.onclick = () => {
        switchView(navDocs, docsView, 'ACERVO_TÉCNICO_NORMATIVO');
        if (docsContent.innerHTML.length < 50) loadResearch();
    };

    const addLog = (msg, type = 'info') => {
        const time = new Date().toLocaleTimeString();
        const log = document.createElement('div');
        log.className = type === 'valid' ? 'status-valid' : 'status-error';
        log.innerHTML = `[${time}] ${msg}`;
        validationOutput.prepend(log);
    };

    // -- CORE LOGIC --
    btnValidate.onclick = async () => {
        const code = sclInput.value;
        if (!code.trim()) return;

        addLog('Iniciando secuencia de validación...');
        try {
            const res = await fetch(`${API_URL}/validate`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ code })
            });
            const data = await res.json();

            if (data.is_valid) {
                addLog('PROCESO FINALIZADO: Código íntegro según IEC 61131-3.', 'valid');
                saveStatus.innerText = 'CODE_VERIFIED';
            } else {
                addLog('FALLO DE COMPILACIÓN: ' + data.errors.map(e => `\n > ${e}`).join(''), 'error');
                saveStatus.innerText = 'SYNTAX_ERROR';
            }
        } catch (e) {
            addLog('ERROR CRÍTICO: No se puede establecer enlace con el núcleo de análisis.', 'error');
        }
    };

    btnSave.onclick = async () => {
        const code = sclInput.value;
        if (!code.trim()) return;
        const name = prompt('IDENTIFICADOR DEL BLOQUE:', 'BLOQUE_NUEVO');
        if (!name) return;

        try {
            await fetch(`${API_URL}/programs`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, description: 'SCL Industrial Lab', code })
            });
            saveStatus.innerText = 'STORAGE_SYNCED';
            loadPrograms();
        } catch (e) { alert('Error de guardado.'); }
    };

    btnExport.onclick = () => {
        const code = sclInput.value;
        if (!code) return;
        const blob = new Blob([code], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'export.scl';
        a.click();
    };

    btnClear.onclick = () => {
        sclInput.value = '';
        validationOutput.innerHTML = '';
        saveStatus.innerText = 'BUFFER_CLEARED';
    };

    async function loadPrograms() {
        try {
            const res = await fetch(`${API_URL}/programs`);
            const programs = await res.json();
            programList.innerHTML = '';
            programs.forEach(p => {
                const div = document.createElement('div');
                div.className = 'library-item';
                div.innerHTML = `<h4>${p.name}</h4><p>${new Date(p.created_at).toLocaleDateString()}</p>`;
                div.onclick = () => {
                    sclInput.value = p.code;
                    switchView(navTool, toolView, 'Laboratorio de SCL');
                    btnValidate.click();
                    saveStatus.innerText = 'BLOCK_LOADED';
                };
                programList.appendChild(div);
            });
        } catch (e) { console.error(e); }
    }

    // -- GENERATOR LOGIC --
    document.querySelectorAll('.add-row').forEach(btn => {
        btn.onclick = (e) => {
            const row = e.target.parentElement.cloneNode(true);
            row.querySelector('input').value = '';
            row.querySelector('button').innerText = '×';
            row.querySelector('button').onclick = () => row.remove();
            e.target.parentElement.parentElement.appendChild(row);
        };
    });

    btnGenerate.onclick = async () => {
        const name = document.getElementById('block-name').value || 'GENERATED_BLOCK';
        const parse = (sel) => Array.from(document.querySelectorAll(sel))
            .map(i => i.value).filter(v => v.includes(':'))
            .map(v => { const [n, t] = v.split(':'); return { name: n, type: t }; });

        try {
            const res = await fetch(`${API_URL}/generate`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    block_type: 'FB', name, description: 'GEN_INDUSTRIAL',
                    inputs: parse('.inp-field'), outputs: parse('.out-field')
                })
            });
            const data = await res.json();
            sclInput.value = data.code;
            switchView(navTool, toolView, 'Laboratorio de SCL');
            btnValidate.click();
        } catch (e) { alert('Error de generación.'); }
    };

    async function loadResearch() {
        try {
            const res = await fetch('/investigacion.md');
            const md = await res.text();
            docsContent.innerHTML = md
                .replace(/^# (.*$)/gim, '<h1>$1</h1>')
                .replace(/^## (.*$)/gim, '<h2>$1</h2>')
                .replace(/^### (.*$)/gim, '<h3>$1</h3>')
                .replace(/^\* (.*$)/gim, '<li>$1</li>')
                .replace(/\*\*(.*)\*\*/gim, '<b>$1</b>')
                .replace(/`(.*)`/gim, '<code>$1</code>')
                .replace(/\n$/gim, '<br>');
        } catch (e) { docsContent.innerText = 'Error al cargar dossier.'; }
    }
});
