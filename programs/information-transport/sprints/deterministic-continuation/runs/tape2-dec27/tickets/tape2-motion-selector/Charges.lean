import Switch

/-! Expose each gate's actual pins once, to compare several losses
    on the same realization, even when some signals are identical. -/
namespace Switch
open LateBlock

variable {α β ι : Type}

structure Node (α : Type) where
  op : Op
  a : Wire α
  b : Wire α
  unary : op = .inv → a = b

def Node.out (r : Node α) := gate r.op r.a r.b
def reads (t : Wire α) (r : Node α) := r.a = t ∨ r.b = t

abbrev signals (xs : List (Node α)) := xs.map Node.out
abbrev has (P : Wire α → Prop) (xs : List (Node α)) := Has P (signals xs)

inductive Wired (P : Wire α → Prop) : List (Node α) → Prop where
  | nil : Wired P []
  | add {xs} (r : Node α) : Wired P xs → has P xs r.a → has P xs r.b → Wired P (r::xs)

variable {P : Wire α → Prop} {Q : Wire β → Prop} {xs : List (Node α)}
  {f t : Wire α} {s : β → α} {n : Nat}

theorem reify {vs} (h : Trace P vs) : ∃ rs, Wired P rs ∧ signals rs = vs := by
  induction h with
  | nil => exact ⟨[],.nil,rfl⟩
  | @add vs a b o _ ha hb un ih =>
    obtain ⟨rs,h,rfl⟩ := ih
    exact ⟨_,.add ⟨o,a,b,un⟩ h ha hb,rfl⟩

theorem explicitGates (h : Realizes P f n) :
    ∃ rs, Wired P rs ∧ has P rs f ∧ rs.length = n := by
  obtain ⟨vs,tr,out,rfl⟩ := h
  obtain ⟨rs,ok,rfl⟩ := reify tr
  exact ⟨rs,ok,out,by simp [signals]⟩

theorem extract {pOut : Wire α → Prop} {p : Node α → Prop} (h : Wired P xs) (out : has P xs f)
    (raws : ∀ a, K a ∨ P a → ¬ pOut a)
    (goal : pOut f)
    (step : ∀ r : Node α, pOut r.out → p r ∨ pOut r.a ∨ pOut r.b) :
    ∃ r ∈ xs, p r := by
  induction h generalizing f with
  | nil =>
    exact False.elim (raws f (by simpa [has,Has,signals] using out) goal)
  | @add xs r _ ha hb ih =>
    have more (ex : ∃ v ∈ xs, p v) : ∃ v ∈ r::xs, p v := by
      obtain ⟨v,mem,hv⟩ := ex
      exact ⟨v,List.mem_cons_of_mem _ mem,hv⟩
    by_cases e : f = r.out
    · subst f
      rcases step r goal with h | h | h
      · exact ⟨r,by simp,h⟩
      · exact more (ih ha h)
      · exact more (ih hb h)
    · exact more (ih (by simpa [has,Has,signals,e] using out) goal)

def toll (s : β → α) (r : Node α) := K (r.a ∘ s) ∨ K (r.b ∘ s)
noncomputable def fees (p : Node α → Prop) : List (Node α) → Nat
  | [] => 0
  | r::rs => fees p rs + bill (p r)

theorem positive {p : Node α → Prop} (h : ∃ r ∈ xs, p r) : 1 ≤ fees p xs := by
  induction xs with
  | nil => simp at h
  | cons r xs ih =>
    rw [fees]
    obtain ⟨v,mem,hv⟩ := h
    rcases List.mem_cons.mp mem with rfl | m
    · have := paid hv
      omega
    · have := ih ⟨v,m,hv⟩
      omega

theorem divide {p q r : Node α → Prop}
    (hp : ∀ v, p v → r v) (hq : ∀ v, q v → r v)
    (dis : ∀ v, p v → q v → False) :
    fees p xs + fees q xs ≤ fees r xs := by
  classical
  induction xs with
  | nil => simp [fees]
  | cons a xs ih =>
    have loc : bill (p a) + bill (q a) ≤ bill (r a) := by
      by_cases e : p a
      · simp [bill,e,show ¬q a from dis a e,hp a e]
      by_cases d : q a
      · simp [bill,e,d,hq a d]
      simp [bill,e,d]
    rw [fees,fees,fees]
    omega

theorem together {p q : Node α → Prop}
    (dis : ∀ v, p v → q v → False) :
    fees p xs + fees q xs ≤ fees (fun v => p v ∨ q v) xs :=
  divide (fun _ hp => .inl hp) (fun _ hq => .inr hq) dis

theorem trim (h : Wired P xs) (pins : ∀ a, P a → Has Q [] (a ∘ s)) :
    ∃ vs, Trace Q vs ∧ vs.length + fees (toll s) xs = xs.length ∧
      ∀ a, has P xs a → Has Q vs (a ∘ s) := by
  induction h with
  | nil =>
    refine ⟨[],.nil,rfl,?_⟩
    rintro a (⟨i,rfl⟩ | h | bad)
    · exact .inl ⟨i,rfl⟩
    · exact pins _ h
    · simp [signals] at bad
  | @add xs r _ ha hb ih =>
    obtain ⟨vs,tr,le,all⟩ := ih
    have un : r.op = .inv → r.a ∘ s = r.b ∘ s := fun e => by rw [r.unary e]
    obtain ⟨ys,ty,out,inc,eq⟩ := extend tr (all _ ha) (all _ hb) un
    refine ⟨ys,ty,?_,?_⟩
    · have e : bill (toll s r) = skip (r.a ∘ s) (r.b ∘ s) := by
        classical
        simp [bill,toll,skip]
      rw [fees,e,List.length_cons]
      omega
    intro a hav
    by_cases e : a = r.out
    · rw [e,Node.out,restrictGate]
      exact out
    exact inc _ (all a (by simpa [has,Has,signals,e] using hav))

theorem limit {c : Nat} (h : Wired P xs) (out : has P xs f)
    (pins : ∀ a, P a → Has Q [] (a ∘ s)) (low : Lower Q (f ∘ s) c) :
    c + fees (toll s) xs ≤ xs.length := by
  obtain ⟨vs,tr,le,all⟩ := trim h pins
  have := low vs.length ⟨vs,tr,all _ out,rfl⟩
  omega

theorem reader {i j : α} (h : Wired P xs) (out : has P xs f)
    (prim : ∀ a, P a → a i ≠ a j → a = t)
    (d : f i ≠ f j) (ne : f ≠ t) : ∃ r ∈ xs, reads t r := by
  apply extract (pOut := fun a => a i ≠ a j ∧ a ≠ t) h out _ ⟨d,ne⟩
  · intro r dr
    rcases dep dr.1 with da | db
    · by_cases e : r.a = t
      · exact .inl (.inl e)
      · exact .inr (.inl ⟨da,e⟩)
    · by_cases e : r.b = t
      · exact .inl (.inr e)
      · exact .inr (.inr ⟨db,e⟩)
  · rintro a (⟨_,rfl⟩ | raw) ⟨diff,bad⟩
    · exact diff rfl
    · exact bad (prim _ raw diff)

def escape (s : β → α) (i j : α) (r : Node α) :=
  ¬K (r.out ∘ s) ∧ ((K (r.a ∘ s) ∧ r.a i ≠ r.a j) ∨ (K (r.b ∘ s) ∧ r.b i ≠ r.b j))

theorem escaped {i j : α} {r : Node α} (h : escape s i j r) : toll s r :=
  h.2.imp And.left And.left

theorem needExit {i j : α} (h : Wired P xs) (out : has P xs f)
    (prim : ∀ a, P a → a i ≠ a j → K (a ∘ s))
    (d : f i ≠ f j) (nc : ¬K (f ∘ s)) : ∃ r ∈ xs, escape s i j r := by
  apply extract (pOut := fun a => a i ≠ a j ∧ ¬ K (a ∘ s)) h out _ ⟨d,nc⟩
  · intro r dr
    rcases dep dr.1 with da | db
    · by_cases e : K (r.a ∘ s)
      · exact .inl ⟨dr.2,.inl ⟨e,da⟩⟩
      · exact .inr (.inl ⟨da,e⟩)
    · by_cases e : K (r.b ∘ s)
      · exact .inl ⟨dr.2,.inr ⟨e,db⟩⟩
      · exact .inr (.inr ⟨db,e⟩)
  · rintro a (⟨_,rfl⟩ | raw) ⟨diff,bad⟩
    · exact diff rfl
    · exact bad (prim _ raw diff)

theorem mustPass {i j : α} (h : Wired P xs) (out : has P xs f)
    (prim : ∀ a, P a → a i ≠ a j → K (a ∘ s))
    (d : f i ≠ f j) (nc : ¬K (f ∘ s)) (low : fees (toll s) xs ≤ 1) :
    ∀ r ∈ xs, toll s r → ¬ K (r.out ∘ s) := by
  have a := positive (needExit h out prim d nc)
  let p := fun r => toll s r ∧ K (r.out ∘ s)
  have b := divide (xs := xs) (p := escape s i j) (q := p) (r := toll s)
    (fun _ e => escaped e) (fun _ e => e.1) (fun _ e k => e.1 k.2)
  intro r mem pay bad
  have := positive (p := p) (xs := xs) ⟨r,mem,pay,bad⟩
  omega
/- At most one additional paid gate. Before that gate all available
   nonconstant signals are invariant on every test pair. Each constant
   signal misses at least one pair. After the gate there is a single
   pair on which every available nonconstant signal is invariant. -/
def equalAt (d : ι → α × α) (a : Wire α) (i : ι) := a (d i).1 = a (d i).2
def ordered (d : ι → α × α) (i₀ : ι) (a : Wire α) :=
  a (d i₀).1 = false → a (d i₀).2 = false
def silent (d : ι → α × α) (i₀ : ι) (s : β → α) (a : Wire α) :=
  (∃ i, equalAt d a i) ∧ (¬ K (a ∘ s) → ∀ i, equalAt d a i) ∧ ordered d i₀ a
def freePin (d : ι → α × α) (i₀ : ι) (s : β → α) (r : Node α) :=
  K (r.out ∘ s) ∧ (ordered d i₀ r.a → ordered d i₀ r.b →
    (∃ i, equalAt d r.out i) ∧ ordered d i₀ r.out)

variable {d : ι → α × α} {i₀ : ι} {exc : Node α → Prop}

theorem same {r : Node α} {i : ι} (a : equalAt d r.a i) (b : equalAt d r.b i) :
    equalAt d r.out i :=
  Classical.byContradiction (fun h => (dep (o := r.op) h).elim (fun e => e a) (fun e => e b))

def extra (s : β → α) (exc : Node α → Prop) (r : Node α) := toll s r ∧ ¬ exc r

theorem isolation (h : Wired P xs)
    (prim : ∀ a, P a → silent d i₀ s a)
    (special : ∀ r, exc r → freePin d i₀ s r)
    (low : fees (extra s exc) xs ≤ 1) :
    (fees (extra s exc) xs = 0 → ∀ a, has P xs a → silent d i₀ s a) ∧
    (∃ i, ∀ a, has P xs a → ¬K (a ∘ s) → equalAt d a i) := by
  induction h with
  | nil =>
    have base : ∀ a, has P [] a → silent d i₀ s a := by
      rintro a (⟨_,rfl⟩ | p | e)
      · exact ⟨⟨i₀,rfl⟩,fun _ _ => rfl,id⟩
      · exact prim _ p
      · simp [signals] at e
    exact ⟨fun _ => base, i₀, fun a ha na => (base a ha).2.1 na i₀⟩
  | @add xs r _ ha hb ih =>
    rw [fees] at low
    obtain ⟨old, i, common⟩ := ih (by omega)
    have before (a) (av : has P (r::xs) a) (ne : a ≠ r.out) : has P xs a := by
      simpa [has,Has,signals,ne] using av
    constructor
    · intro z a av
      rw [fees] at z
      have prior := old (by omega)
      by_cases e : a = r.out
      · subst a
        by_cases p : toll s r
        · have ex : exc r := Classical.byContradiction (fun no => by
            have := paid (p := extra s exc r) ⟨p,no⟩
            omega)
          have sp := special _ ex
          obtain ⟨eq,ord⟩ := sp.2 (prior _ ha).2.2 (prior _ hb).2.2
          exact ⟨eq,fun ne => False.elim (ne sp.1),ord⟩
        have ea := (prior r.a ha).2.1 (fun k => p (.inl k))
        have eb := (prior r.b hb).2.1 (fun k => p (.inr k))
        exact ⟨⟨i₀,same (ea i₀) (eb i₀)⟩,fun _ j => same (ea j) (eb j),
          fun e => (same (r := r) (ea i₀) (eb i₀)).symm.trans e⟩
      exact prior a (before a av e)
    · by_cases charged : extra s exc r
      · have := paid charged
        have prior := old (by omega)
        have joint : ∃ j, ¬K (r.out ∘ s) → equalAt d r.out j := by
          by_cases na : K (r.a ∘ s)
          · obtain ⟨j,hj⟩ := (prior _ ha).1
            refine ⟨j,fun ne => same hj ((prior _ hb).2.1 ?_ j)⟩
            intro nb
            apply ne
            rw [Node.out,restrictGate]
            obtain ⟨a,ea⟩ := na
            obtain ⟨b,eb⟩ := nb
            rw [ea,eb]
            cases r.op <;> exact ⟨_,rfl⟩
          obtain ⟨j,hj⟩ := (prior _ hb).1
          exact ⟨j,fun _ => same ((prior _ ha).2.1 na j) hj⟩
        obtain ⟨j,hj⟩ := joint
        refine ⟨j,?_⟩
        intro a av nc
        by_cases e : a = r.out
        · subst a; exact hj nc
        exact (prior _ (before a av e)).2.1 nc j
      refine ⟨i,?_⟩
      intro a av nc
      by_cases e : a = r.out
      · subst a
        have no : ¬toll s r := fun t => charged ⟨t,fun ex => nc (special r ex).1⟩
        exact same (common _ ha (fun k => no (.inl k))) (common _ hb (fun k => no (.inr k)))
      exact common a (before a av e) nc

theorem twoExtra (h : Wired P xs) (out : has P xs f)
    (prim : ∀ a, P a → silent d i₀ s a)
    (special : ∀ r, exc r → freePin d i₀ s r)
    (varies : ∀ i, ¬equalAt d f i) (nc : ¬K (f ∘ s)) :
    2 ≤ fees (extra s exc) xs := by
  by_cases b : fees (extra s exc) xs ≤ 1
  · obtain ⟨_,i,hv⟩ := isolation h prim special b
    exact False.elim (varies i (hv f out nc))
  omega

#print axioms limit
#print axioms twoExtra
end Switch
