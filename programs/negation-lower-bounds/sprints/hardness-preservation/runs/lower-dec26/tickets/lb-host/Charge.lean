import Std

/-!
Charge lost binary gates on a restricted acyclic circuit while exposing
the input of the first NOT. A live list represents edges, with free copies
and permutations. A computed stock represents reusable wires.
-/
namespace Host.Charge
abbrev Wire (X : Type) := X → Bool
abbrev Pool (X : Type) := Wire X → Prop
variable {X Y : Type}

def bin (op : Bool) (f g : Wire X) : Wire X :=
  fun x => if op then f x && g x else f x || g x
def inv (f : Wire X) : Wire X := fun x => !(f x)
def kon (a : Bool) : Wire X := fun _ => a

/-- All live edges are eventually consumed or output. The tag records
the first NOT input. Counts are binary gates and NOTs separately. -/
inductive Tape (src : List (Wire X)) :
    List (Wire X) → Nat → Nat → Option (Wire X) → Prop where
  | start : Tape src src 0 0 none
  | perm {u v b q a} : Tape src u b q a → u.Perm v → Tape src v b q a
  | copy {f u b q a} : Tape src (f::u) b q a → Tape src (f::f::u) b q a
  | const {u b q a} (d : Bool) : Tape src u b q a → Tape src (kon d::u) b q a
  | pair {f g u b q a} (op : Bool) : Tape src (f::g::u) b q a →
      Tape src (bin op f g::u) (b+1) q a
  | first {f u b q} : Tape src (f::u) b q none →
      Tape src (inv f::u) b (q+1) (some f)
  | later {f u b q a} : Tape src (f::u) b q (some a) →
      Tape src (inv f::u) b (q+1) (some a)

def add (P : Pool Y) (f : Wire Y) : Pool Y := fun g => P g ∨ g = f

inductive Stock (I : Pool Y) : Pool Y → Nat → Nat → Prop where
  | init : Stock I I 0 0
  | pair {P b q f g} (op : Bool) : Stock I P b q → P f → P g →
      Stock I (add P (bin op f g)) (b+1) q
  | invert {P b q f} : Stock I P b q → P f → Stock I (add P (inv f)) b (q+1)

variable {src u : List (Wire X)} {b q : Nat} {I P : Pool Y} {ρ : Y → X}
  {D : Y → Prop} {a : Option (Wire X)} {f g : Wire X}

theorem Stock.initial (s : Stock I P b q) : ∀ h, I h → P h := by
  induction s with
  | init => exact fun _ e => e
  | pair _ _ _ _ ih => exact fun h e => Or.inl (ih h e)
  | invert _ _ ih => exact fun h e => Or.inl (ih h e)

def fixed (ρ : Y → X) (f : Wire X) := ∃ d, ∀ y, f (ρ y) = d

noncomputable def marks (ρ : Y → X) (u : List (Wire X)) : Nat := by
  classical
  exact (u.filter (fun w => decide (fixed ρ w))).length

theorem mark_yes (h : fixed ρ f) : marks ρ (f::u) = marks ρ u + 1 := by
  simp [marks,h]

theorem mark_no (h : ¬ fixed ρ f) : marks ρ (f::u) = marks ρ u := by
  simp [marks,h]

theorem mark_inc (ρ : Y → X) (f : Wire X) (u : List (Wire X)) :
    marks ρ u ≤ marks ρ (f::u) ∧ marks ρ (f::u) ≤ marks ρ u + 1 := by
  by_cases h : fixed ρ f
  · simp [mark_yes h]
  · simp [mark_no h]

theorem mark_inv : marks ρ (f::u) ≤ marks ρ (inv f::u) := by
  by_cases h : fixed ρ f
  · rw [mark_yes h]
    obtain ⟨d,hd⟩ := h
    have hi : fixed ρ (inv f) := ⟨!d, fun y => by simp [inv,hd]⟩
    simp [mark_yes hi]
  · rw [mark_no h]
    exact (mark_inc ..).1

theorem mark_pair (op : Bool) :
    marks ρ (f::g::u) ≤ marks ρ (bin op f g::u) + 1 := by
  have h := (mark_inc ρ (bin op f g) u).1
  by_cases x : fixed ρ f
  · rw [mark_yes x]
    by_cases y : fixed ρ g
    · rw [mark_yes y]
      obtain ⟨a,ha⟩ := x
      obtain ⟨b,hb⟩ := y
      have hc : fixed ρ (bin op f g) :=
        ⟨if op then a && b else a || b, fun y => by simp [bin,ha,hb]⟩
      simp [mark_yes hc]
    · rw [mark_no y]
      omega
  · rw [mark_no x]
    have := (mark_inc ρ g u).2
    omega

/-- Before the cut, wires must be exact everywhere. Afterwards, only
agreement on D is needed. The positive first signal stays exact everywhere. -/
def fits (ρ : Y → X) (D : Y → Prop) (a : Option (Wire X)) (P : Pool Y) (f : Wire X) :=
  ∃ h, P h ∧ ∀ y, (a = none ∨ D y) → h y = f (ρ y)

def haveAll (ρ : Y → X) (D : Y → Prop) (a : Option (Wire X)) (P : Pool Y)
    (u : List (Wire X)) := ∀ f ∈ u, fits ρ D a P f

def saved (ρ : Y → X) (P : Pool Y) (a : Option (Wire X)) :=
  ∀ g, a = some g → P (g ∘ ρ)

theorem append {h : Wire Y} (yes : haveAll ρ D a P u) :
    haveAll ρ D a (add P h) u := by
  intro f hf
  obtain ⟨w,p,e⟩ := yes f hf
  exact ⟨w,Or.inl p,e⟩

theorem cons (new : fits ρ D a P f) (old : haveAll ρ D a P u) :
    haveAll ρ D a P (f::u) := by
  intro g hg
  rcases List.mem_cons.mp hg with rfl | h
  · exact new
  · exact old _ h

theorem fold (c : ∀ d, P (kon d)) (op : Bool)
    (hf : fits ρ D a P f) (hg : fits ρ D a P g)
    (fixedIn : fixed ρ f ∨ fixed ρ g) : fits ρ D a P (bin op f g) := by
  obtain ⟨x,px,hx⟩ := hf
  obtain ⟨y,py,hy⟩ := hg
  rcases fixedIn with ⟨d,hd⟩ | ⟨d,hd⟩ <;> cases op <;> cases d
  · exact ⟨y,py,fun t h => by simp [bin,hd,hy t h]⟩
  · exact ⟨_,c true,fun t _ => by simp [bin,hd,kon]⟩
  · exact ⟨_,c false,fun t _ => by simp [bin,hd,kon]⟩
  · exact ⟨y,py,fun t h => by simp [bin,hd,hy t h]⟩
  · exact ⟨x,px,fun t h => by simp [bin,hd,hx t h]⟩
  · exact ⟨_,c true,fun t _ => by simp [bin,hd,kon]⟩
  · exact ⟨_,c false,fun t _ => by simp [bin,hd,kon]⟩
  · exact ⟨x,px,fun t h => by simp [bin,hd,hx t h]⟩

def paid (a : Option (Wire X)) : Nat := if a.isSome then 1 else 0

/-- Simulate the whole tape on the restriction, removing a NOT when
present. Each marked edge consumed in excess of marked edges produced
saves one binary gate. -/
theorem prune (t : Tape src u b q a) (input : ∀ f ∈ src, I (f ∘ ρ))
    (c : ∀ d, I (kon d)) (D : Y → Prop)
    (cut : ∀ g, a = some g → ∃ d, ∀ y, D y → inv g (ρ y) = d) :
    ∃ P s r, Stock I P s r ∧ s + marks ρ src ≤ b + marks ρ u ∧ r + paid a ≤ q ∧
             haveAll ρ D a P u ∧ saved ρ P a := by
  induction t with
  | start =>
    exact ⟨I,0,0,.init,Nat.le_refl _,Nat.le_refl _,
      fun f hf => ⟨_,input _ hf,fun _ _ => rfl⟩, fun _ e => by cases e⟩
  | @perm u v b q a _ perm ih =>
    obtain ⟨P,s,r,S,B,Q,H,G⟩ := ih cut
    refine ⟨P,s,r,S,?_,Q,fun w hw => H w (perm.mem_iff.mpr hw),G⟩
    have he : marks ρ u = marks ρ v := by
      unfold marks
      exact (perm.filter _).length_eq
    exact he ▸ B
  | @copy f u b q a _ ih =>
    obtain ⟨P,s,r,S,B,Q,H,G⟩ := ih cut
    have := (mark_inc ρ f (f::u)).1
    exact ⟨P,s,r,S,by omega,Q,cons (H f (by simp)) H,G⟩
  | @const u b q a d _ ih =>
    obtain ⟨P,s,r,S,B,Q,H,G⟩ := ih cut
    have := (mark_inc ρ (kon d) u).1
    exact ⟨P,s,r,S,by omega,Q,cons ⟨_,S.initial _ (c d),fun _ _ => rfl⟩ H,G⟩
  | @pair f g u b q a op _ ih =>
    obtain ⟨P,s,r,S,B,Q,H,G⟩ := ih cut
    have F := H f (by simp)
    have K := H g (by simp)
    have U : haveAll ρ D a P u := fun w hw => H _ (by simp [hw])
    by_cases l : fixed ρ f ∨ fixed ρ g
    · have e := mark_pair (ρ := ρ) (u := u) (f := f) (g := g) op
      exact ⟨P,s,r,S,by omega,Q,cons (fold (fun d => S.initial _ (c d)) op F K l) U,G⟩
    · obtain ⟨x,px,hx⟩ := F
      obtain ⟨y,py,hy⟩ := K
      rw [mark_no (fun h => l (.inl h)), mark_no (fun h => l (.inr h))] at B
      have := (mark_inc ρ (bin op f g) u).1
      refine ⟨_,_,_,S.pair op px py,by omega,Q,cons ?_ (append U),fun _ e => Or.inl (G _ e)⟩
      exact ⟨_, Or.inr rfl, fun w hw => by simp [bin,hx w hw,hy w hw]⟩
  | @first f u b q _ ih =>
    obtain ⟨P,s,r,S,B,Q,H,_⟩ := ih (fun _ e => by cases e)
    obtain ⟨w,pw,ew⟩ := H f (by simp)
    obtain ⟨d,hd⟩ := cut f rfl
    have := mark_inv (ρ := ρ) (u := u) (f := f)
    have eq : w = f ∘ ρ := funext (fun y => ew y (.inl rfl))
    refine ⟨P,s,r,S,by omega,by simp [paid] at Q ⊢; omega,cons ?_ ?_,?_⟩
    · refine ⟨_,S.initial _ (c d),fun y hy => ?_⟩
      exact (hd y (hy.resolve_left (by simp))).symm
    · intro v hv
      obtain ⟨z,pz,ez⟩ := H v (by simp [hv])
      exact ⟨z,pz,fun y _ => ez y (.inl rfl)⟩
    · intro v h
      cases h
      exact eq ▸ pw
  | @later f u b q a _ ih =>
    obtain ⟨P,s,r,S,B,Q,H,G⟩ := ih cut
    obtain ⟨w,pw,ew⟩ := H f (by simp)
    have := mark_inv (ρ := ρ) (u := u) (f := f)
    have U : haveAll ρ D (some a) P u := fun v hv => H _ (by simp [hv])
    refine ⟨_,_,_,S.invert pw,by omega,by omega,cons ?_ (append U), fun _ e => Or.inl (G _ e)⟩
    exact ⟨_,Or.inr rfl, fun y h => by simp [inv,ew y h]⟩

variable {Z : Type}

/-- For OR, a one above a bottom input is forced. For AND, a zero
below a top input is forced. -/
def forces (e : Bool) (t : Z) (w : Wire (Z × Z)) :=
  ∀ x y, w (x,t) ≠ e → w (x,y) ≠ e

theorem force_bin {e : Bool} {t : Z} {w v : Wire (Z × Z)}
    (hw : forces e t w) (hv : forces e t v) (op : Bool) : forces e t (bin op w v) := by
  intro x y
  have hx := hw x y
  have hy := hv x y
  have ordered : ∀ a b c d r s : Bool, (a ≠ r → b ≠ r) → (c ≠ r → d ≠ r) →
      (if s then a && c else a || c) ≠ r → (if s then b && d else b || d) ≠ r := by decide
  exact ordered _ _ _ _ e op hx hy

theorem first_forces {src u : List (Wire (Z × Z))} {a : Option (Wire (Z × Z))}
    {e : Bool} {t : Z} (tape : Tape src u b q a)
    (h : ∀ w ∈ src, forces e t w) :
    (a = none → ∀ w ∈ u, forces e t w) ∧ (∀ w, a = some w → forces e t w) := by
  induction tape with
  | start => exact ⟨fun _ => h,fun _ E => by cases E⟩
  | perm _ perm ih => exact ⟨fun E w hw => ih.1 E _ (perm.mem_iff.mpr hw),ih.2⟩
  | copy _ ih =>
    refine ⟨fun E w hw => ih.1 E w ?_,ih.2⟩
    simpa using hw
  | const d _ ih =>
    refine ⟨?_,ih.2⟩
    intro E w hw
    rcases List.mem_cons.mp hw with rfl|m
    · exact fun _ _ ne => ne
    · exact ih.1 E _ m
  | pair op _ ih =>
    refine ⟨?_,ih.2⟩
    intro E w hw
    rcases List.mem_cons.mp hw with rfl|m
    · exact force_bin (ih.1 E _ (by simp)) (ih.1 E _ (by simp)) op
    · exact ih.1 E _ (by simp [m])
  | first _ ih =>
    refine ⟨(fun E => by cases E), ?_⟩
    intro w E
    cases E
    exact ih.1 rfl _ (by simp)
  | later _ ih => exact ⟨(fun E => by cases E),ih.2⟩

def halves (e : Bool) (F : Wire Z) : Wire (Z × Z) :=
    bin e (fun v => F v.1) (fun v => F v.2)

theorem pinned {w : Wire (Z × Z)} {F : Wire Z} {v : Z → Z × Z}
    (h : ∀ y, w (v y) = F y) (nc : ∃ l r, F l ≠ F r) : marks v [w] = 0 := by
  have n : ¬ fixed v w := by
    obtain ⟨l,r,lr⟩ := nc
    rintro ⟨d,hd⟩
    apply lr
    rw [← h, ← h, hd, hd]
  rw [mark_no n]
  simp [marks]

/-- Size includes the NOTs. The surviving circuit uses at least k fewer
total gates and at least one fewer NOT, for either choice of connective. -/
theorem halve {src : List (Wire (Z × Z))} {g : Wire (Z × Z)}
    {I : Pool Z} {F : Wire Z} {e : Bool} {t : Z} {k : Nat}
    (tape : Tape src [halves e F] b q (some g))
    (neutral : F t = e) (nc : ∃ l r, F l ≠ F r)
    (mono : ∀ w ∈ src, forces e t w) (constants : ∀ d, I (kon d))
    (inputs : ∀ x, ∀ w ∈ src, I (fun y => w (x,y)) ∧ I (fun y => w (y,x)))
    (credit : ∀ x, k ≤ marks (fun y => (x,y)) src ∧ k ≤ marks (fun y => (y,x)) src) :
    ∃ P s r, Stock I P s r ∧ P F ∧ s+r+k ≤ b+q ∧ r+1 ≤ q := by
  have up := (first_forces tape mono).2 g rfl
  by_cases hit : ∃ x, F x = e ∧ g (x,t) ≠ e
  · obtain ⟨x,fx,hg⟩ := hit
    let v : Z → Z × Z := fun y => (x,y)
    have eq (y) : halves e F (v y) = F y := by
      unfold halves bin v
      simp only [fx]
      cases e <;> simp
    have constant (w) (hw : some g = some w) : ∃ d, ∀ y, True → inv w (v y) = d := by
      cases hw
      refine ⟨e,fun y _ => ?_⟩
      have := up x y hg
      unfold inv v
      cases e <;> simp_all
    obtain ⟨P,s,r,S,B,Q,H,_⟩ := prune (ρ := v) tape
      (fun w hw => (inputs x w hw).1) constants (fun _ => True) constant
    rw [pinned eq nc] at B
    have mk : k ≤ marks v src := (credit x).1
    obtain ⟨h,ph,he⟩ := H _ (List.mem_cons_self ..)
    have hf : h = F := funext fun y => (he y (.inr trivial)).trans (eq y)
    have qq : r+1 ≤ q := Q
    exact ⟨P,s,r,S,hf ▸ ph,by omega,qq⟩
  · let v : Z → Z × Z := fun y => (y,t)
    have eq (y) : halves e F (v y) = F y := by
      unfold halves bin v
      simp only [neutral]
      cases e <;> simp
    let good : Z → Prop := fun y => g (v y) = e
    have constant (w) (hw : some g = some w) : ∃ d, ∀ y, good y → inv w (v y) = d := by
      cases hw
      exact ⟨!e, fun y hy => congrArg Bool.not hy⟩
    obtain ⟨P,s,r,S,B,Q,H,G⟩ := prune (ρ := v) tape
      (fun w hw => (inputs t w hw).2) constants good constant
    rw [pinned eq nc] at B
    have mk : k ≤ marks v src := (credit t).2
    obtain ⟨h,ph,he⟩ := H _ (List.mem_cons_self ..)
    have fix : bin e (g ∘ v) h = F := by
      funext y
      simp only [bin,Function.comp_apply]
      by_cases ok : g (v y) = e
      · rw [ok,he y (.inr ok),eq]
        cases e <;> simp
      · have bad : F y ≠ e := fun fy => hit ⟨y,fy,ok⟩
        cases e <;> simp_all
    have qq : r+1 ≤ q := Q
    exact ⟨_,_,_,S.pair e (G g rfl) ph,Or.inr fix.symm,by omega,qq⟩

/-- If no NOT is present, fixing the neutral side also saves the
claimed number of gates. Natural subtraction handles a zero budget. -/
theorem two_blocks {src : List (Wire (Z × Z))} {a : Option (Wire (Z × Z))}
    {I : Pool Z} {F : Wire Z} {e : Bool} {t : Z} {k : Nat}
    (tape : Tape src [halves e F] b q a)
    (neutral : F t = e) (nc : ∃ l r, F l ≠ F r)
    (mono : ∀ w ∈ src, forces e t w) (constants : ∀ d, I (kon d))
    (inputs : ∀ x, ∀ w ∈ src, I (fun y => w (x,y)) ∧ I (fun y => w (y,x)))
    (credit : ∀ x, k ≤ marks (fun y => (x,y)) src ∧ k ≤ marks (fun y => (y,x)) src) :
    ∃ P s r, Stock I P s r ∧ P F ∧ s+r+k ≤ b+q ∧ r ≤ q-1 := by
  cases a with
  | some g =>
    obtain ⟨P,s,r,S,H,B,Q⟩ := halve tape neutral nc mono constants inputs credit
    exact ⟨P,s,r,S,H,B,by omega⟩
  | none =>
    let v : Z → Z × Z := fun y => (y,t)
    have eq (y) : halves e F (v y) = F y := by
      unfold halves bin v
      simp only [neutral]
      cases e <;> simp
    obtain ⟨P,s,r,S,B,Q,H,_⟩ := prune (ρ := v) tape
      (fun w hw => (inputs t w hw).2) constants (fun _ => True) (fun _ e => by cases e)
    rw [pinned eq nc] at B
    have mk : k ≤ marks v src := (credit t).2
    obtain ⟨h,ph,he⟩ := H _ (List.mem_cons_self ..)
    have hf : h = F := funext fun y => (he y (.inr trivial)).trans (eq y)
    have zero {U : List (Wire (Z × Z))} {b q : Nat} {a : Option (Wire (Z × Z))}
        (T : Tape src U b q a) : a = none → q = 0 := by
      induction T with
      | start => exact fun _ => rfl
      | perm _ _ ih | copy _ ih | const _ _ ih | pair _ _ ih => exact ih
      | first _ _ | later _ _ => intro e; cases e
    have := zero tape rfl
    exact ⟨P,s,r,S,hf ▸ ph,by omega,by omega⟩

#print axioms prune
#print axioms halve
#print axioms two_blocks
end Host.Charge
