import Std

/-! Marker settings in the reverse implication of the signed endpoint criterion.
    Work at one fixed data pivot of the original source. I indexes active
    vertices, E indexes edges. The proof needs only disjointness from the
    requesting edge, so it allows arbitrary specified families of labels. -/
namespace MarkerSites

variable {I E : Type}
abbrev SetOf (I : Type) := I → Prop
def meets (x y : SetOf I) := ∃ i, x i ∧ y i

structure Graph (I E : Type) where
  edge : E → SetOf I
  allowed : E → SetOf I → Prop
  outside : ∀ ⦃e x⦄, allowed e x → ¬meets (edge e) x

structure Tag (I E : Type) where
  v : SetOf I
  p : SetOf E
  q : SetOf E

abbrev Vec (I E : Type) := I → Tag I E → Prop
def sub (t u : Tag I E) :=
  (∀ i, t.v i → u.v i) ∧ (∀ e, t.p e → u.p e) ∧ (∀ e, t.q e → u.q e)
def mono (b : Vec I E) := ∀ i ⦃t u⦄, sub t u → b i t → b i u

variable (g : Graph I E)
def K (t : Tag I E) := ∃ e, t.p e ∧ ∀ i, g.edge e i → t.v i
def L (t : Tag I E) := K g t ∨ ∀ e, t.q e ∨ meets (g.edge e) t.v
def guard (z : Prop) (t : Tag I E) := K g t ∨ (z ∧ L g t)
def pivot (t : Tag I E) := ¬K g t ∧ L g t

open Classical in
def image (b : Vec I E) (t : Tag I E) (e : E) : Tag I E :=
  { t with v := fun i => if g.edge e i then ¬b i t else t.v i }

def passes (z : Prop) (b : Vec I E) :=
  ∀ t, pivot g t → ∀ e, guard g z (image g b t e) ↔ guard g z t

def low (e : E) (x : SetOf I) : Tag I E :=
  ⟨x, fun s => s = e, fun s => ¬meets (g.edge s) x⟩
def high (d : E) (c : SetOf I) : Tag I E :=
  ⟨fun i => ¬c i, fun s => meets (g.edge s) c, fun s => s ≠ d⟩

-- Requests can conflict at an endpoint they share when touch holds.
def touch (e d : E) (x c : SetOf I) :=
  meets (g.edge d) x ∧ meets (g.edge e) c ∧ ¬meets x c

variable {e d : E} {x c : SetOf I} {b : Vec I E} {z : Prop}

theorem ordered (h : touch g e d x c) : sub (low g e x) (high g d c) := by
  refine ⟨fun i xi ci => h.2.2 ⟨i,xi,ci⟩, ?_, ?_⟩
  · intro s se
    change s = e at se
    subst s
    exact h.2.1
  · intro s qs sd
    subst s
    exact qs h.1

theorem pivotLow (ok : g.allowed e x) (nonempty : ∃ i, g.edge e i) :
    pivot g (low g e x) := by
  constructor
  · rintro ⟨s, se, hit⟩
    change s = e at se
    subst s
    obtain ⟨i,hi⟩ := nonempty
    exact g.outside ok ⟨i,hi,hit i hi⟩
  · right
    intro s
    exact Classical.em _ |>.symm

theorem pivotHigh (ok : g.allowed d c) (nonempty : ∃ i, g.edge d i) :
    pivot g (high g d c) := by
  constructor
  · rintro ⟨s, ⟨i,si,ci⟩, hit⟩
    exact hit i si ci
  · right
    intro s
    by_cases sd : s = d
    · subst s
      obtain ⟨i,hi⟩ := nonempty
      exact .inr ⟨i,hi,fun ci => g.outside ok ⟨i,hi,ci⟩⟩
    · exact .inl sd


abbrev Choices (I E : Type) := E → SetOf I → SetOf I
def covers (r : Choices I E) :=
  ∀ e x, g.allowed e x → ∃ i, g.edge e i ∧ r e x i
def hasPlan :=
  ∃ p n, covers g p ∧ covers g n ∧
    ∀ e d x c i, g.edge e i → g.edge d i → touch g e d x c →
      p e x i → n d c i → False

def J (b : Vec I E) := covers g (fun e x i => b i (low g e x))

theorem positive {b' : Vec I E} (le : ∀ i t, b i t → b' i t) : J g b → J g b' := by
  intro h e x ok
  obtain ⟨i, hi, one⟩ := h e x ok
  exact ⟨i,hi,le _ _ one⟩

variable (edges : ∀ e, ∃ i, g.edge e i)
include edges

theorem lowOnes (pass : passes g z b) (off : ¬z) : J g b := by
  classical
  intro e x ok
  have p := pivotLow g ok (edges e)
  apply Classical.byContradiction
  intro failure
  have hit : K g (image g b (low g e x) e) := by
    refine ⟨e, rfl, ?_⟩
    intro i hi
    simp only [image, if_pos hi]
    exact fun one => failure ⟨i,hi,one⟩
  exact ((pass _ p e).mp (.inl hit)).elim p.1 (fun h => off h.1)

theorem highZeros (pass : passes g z b) (onG : z) :
    covers g (fun d c i => ¬b i (high g d c)) := by
  classical
  intro d c ok
  have p := pivotHigh g ok (edges d)
  let t := high g d c
  apply Classical.byContradiction
  intro failure
  have empty (i : I) (hi : g.edge d i) : ¬(image g b t d).v i := by
    simp only [image, if_pos hi]
    exact fun zero => failure ⟨i, hi, zero⟩
  have nk : ¬K g (image g b t d) := by
    rintro ⟨s,ps,all⟩
    apply p.1
    refine ⟨s,ps,?_⟩
    intro i hi
    by_cases di : g.edge d i
    · exact (empty i di (all i hi)).elim
    · simpa only [image, if_neg di] using all i hi
  have gl := (pass _ p d).mpr (.inr ⟨onG,p.2⟩)
  have clauses := ((gl.resolve_left nk).2.resolve_left nk)
  obtain ⟨i,hi,vi⟩ := (clauses d).resolve_left (fun h => h rfl)
  exact empty i hi vi

theorem extract (fail : ¬hasPlan g) (pos : mono b) (pass : passes g z b) :
    J g b ↔ ¬z := by
  refine ⟨?_, lowOnes g edges pass⟩
  intro ones onG
  apply fail
  refine ⟨(fun e x i => b i (low g e x)), (fun d c i => ¬b i (high g d c)),
    ones, highZeros g edges pass onG, ?_⟩
  intro e d x c i _ _ contact one zero
  exact zero (pos i (ordered g contact) one)

#print axioms ordered
#print axioms positive
#print axioms extract

end MarkerSites
