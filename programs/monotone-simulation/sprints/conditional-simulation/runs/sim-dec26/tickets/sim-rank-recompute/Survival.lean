import Mathlib.Data.Finset.Card
import Mathlib.Order.Monotone.Basic

/-! A filter is applied to a labelled row relation. Symmetry is not needed.
The old edges that may be lost have minimum data at their source.
For symmetric graphs this premise applies to both orientations. -/
namespace Recompute
open Finset
abbrev Data := Option ℕ → ℕ
abbrev Rule := {p : Data → Prop // Monotone p}
abbrev Graph (V : Type) := V → Finset V

variable {V : Type} [DecidableEq V]

def obs (G : Graph V) (x : V) : Data
  | none => (G x).card
  | some t => ((insert x (G x)).filter (fun y => t ≤ (G y).card)).card

theorem obsMono {G H : Graph V} (le : G ≤ H) (x : V) : obs G x ≤ obs H x := by
  intro t
  cases t with
  | none => exact card_le_card (le x)
  | some t =>
    apply card_le_card
    intro y hy
    obtain ⟨mem, deg⟩ := mem_filter.mp hy
    exact mem_filter.mpr ⟨insert_subset_insert x (le x) mem,
      deg.trans (card_le_card (le y))⟩

/-- A single replacement neighbor witnesses comparison at all thresholds.
All other closed rows may use obsMono's simpler argument with row inclusion. -/
theorem replaceObs {G H : Graph V} (x b u : V)
    (inc : ∀ y, (G y).card ≤ (H y).card)
    (new : u ∈ H x) (fresh : u ∉ insert x (G x))
    (pays : (G b).card ≤ (H u).card)
    (keep : ∀ y ∈ G x, y ≠ b → y ∈ H x) :
    obs G x ≤ obs H x := by
  intro t
  cases t with
  | none => exact inc x
  | some t =>
    let A := (insert x (G x)).filter (fun y => t ≤ (G y).card)
    let B := (insert x (H x)).filter (fun y => t ≤ (H y).card)
    let f := fun y => if y = b then u else y
    have send : A.image f ⊆ B := by
      intro z hz
      obtain ⟨y, hy, rfl⟩ := mem_image.mp hz
      obtain ⟨mem, deg⟩ := mem_filter.mp hy
      by_cases eq : y = b
      · subst y
        rw [show f b = u by simp [f]]
        exact mem_filter.mpr ⟨mem_insert_of_mem new, deg.trans pays⟩
      rw [show f y = y by simp [f, eq]]
      refine mem_filter.mpr ⟨?_, deg.trans (inc y)⟩
      rcases mem_insert.mp mem with rfl | h
      · exact mem_insert_self _ _
      exact mem_insert_of_mem (keep _ h eq)
    have inj : Set.InjOn f A := by
      intro y hy z hz eq
      have a := (mem_filter.mp hy).1
      have c := (mem_filter.mp hz).1
      unfold f at eq
      split at eq <;> split at eq
      · exact ‹y = b›.trans ‹z = b›.symm
      · exact (fresh (eq.symm ▸ c)).elim
      · exact (fresh (eq ▸ a)).elim
      · exact eq
    exact (card_image_of_injOn inj).symm.le.trans (card_le_card send)

/-- For a row not incident to the deletion. -/
theorem keptObs {G H : Graph V} (x : V)
    (inc : ∀ y, (G y).card ≤ (H y).card)
    (keep : G x ⊆ H x) : obs G x ≤ obs H x := by
  intro t
  cases t with
  | none => exact inc x
  | some t =>
    apply card_le_card
    intro y hy
    obtain ⟨mem, deg⟩ := mem_filter.mp hy
    exact mem_filter.mpr ⟨insert_subset_insert x keep mem, deg.trans (inc y)⟩

noncomputable def prune (r : Rule) (G : Graph V) : Graph V := by
  classical
  exact fun x => (G x).filter (fun y => r.val (obs G x) ∧ r.val (obs G y))

theorem retained (r : Rule) (G : Graph V) (x y : V) :
    y ∈ prune r G x ↔ y ∈ G x ∧ r.val (obs G x) ∧ r.val (obs G y) := by
  classical
  simp [prune]

theorem pruneMono (r : Rule) : Monotone (prune (V := V) r) := by
  intro X Y xy x y hy
  obtain ⟨edge, a, b⟩ := (retained _ _ _ _).mp hy
  exact (retained _ _ _ _).mpr ⟨xy x edge, r.property (obsMono xy x) a,
    r.property (obsMono xy y) b⟩

structure Step (X Y : Graph V) (m : Data) : Prop where
  lower : ∀ x y, y ∈ X x ∨ y ∈ Y x → m ≤ obs X x ∧ m ≤ obs X y
  grows : ∀ x, obs X x ≤ obs Y x
  lost : ∀ x y, y ∈ X x → y ∉ Y x → obs X x = m

variable {X Y : Graph V} {m : Data}

/-- This predicate gives a known comparison even before the edge is chosen. -/
def Cert (a : Prop) (X Y U W : Graph V) : Prop :=
  (a → U = X ∧ W = Y) ∧ (¬ a → U ≤ W)

theorem one (h : Step X Y m) (r : Rule) :
    Cert (r.val m) X Y (prune r X) (prune r Y) := by
  constructor
  · intro pass
    constructor
    · funext x
      ext y
      rw [retained]
      exact ⟨And.left, fun e =>
        let a := h.lower x y (Or.inl e)
        ⟨e, r.property a.1 pass, r.property a.2 pass⟩⟩
    · funext x
      ext y
      rw [retained]
      exact ⟨And.left, fun e =>
        let a := h.lower x y (Or.inr e)
        ⟨e, r.property (a.1.trans (h.grows x)) pass, r.property (a.2.trans (h.grows y)) pass⟩⟩
  intro fail x y hy
  obtain ⟨edge, a, b⟩ := (retained _ _ _ _).mp hy
  refine (retained _ _ _ _).mpr ⟨?_, r.property (h.grows x) a, r.property (h.grows y) b⟩
  by_contra gone
  rw [h.lost x y edge gone] at a
  contradiction

inductive Expr
  | raw
  | next (e : Expr) (r : Rule)
  | both (a b : Expr)
  | either (a b : Expr)

def flag (m : Data) : Expr → Prop
  | .raw => True
  | .next e r => flag m e ∧ r.val m
  | .both a b => flag m a ∧ flag m b
  | .either a b => flag m a ∨ flag m b

noncomputable def run (G : Graph V) : Expr → Graph V
  | .raw => G
  | .next e r => prune r (run G e)
  | .both a b => run G a ⊓ run G b
  | .either a b => run G a ⊔ run G b

theorem thin (G : Graph V) (e : Expr) : run G e ≤ G := by
  induction e with
  | raw => exact le_rfl
  | next e r ih =>
    rw [run]
    exact le_trans (fun x _ hy => ((retained r (run G e) x _).mp hy).1) ih
  | both a b i _ => exact inf_le_of_left_le i
  | either a b i j => exact sup_le i j

theorem dichotomy (h : Step X Y m) (e : Expr) :
    Cert (flag m e) X Y (run X e) (run Y e) := by
  classical
  induction e with
  | raw => exact ⟨fun _ => ⟨rfl, rfl⟩, fun n => (n trivial).elim⟩
  | next e r i =>
    simp only [flag, run]
    by_cases a : flag m e
    · rw [(i.1 a).1, (i.1 a).2, and_iff_right a]
      exact one h r
    exact ⟨fun p => (a p.1).elim, fun _ => pruneMono r (i.2 a)⟩
  | both a b i j =>
    simp only [flag, run]
    by_cases u : flag m a
    · rw [(i.1 u).1, (i.1 u).2, inf_eq_right.mpr (thin X b),
        inf_eq_right.mpr (thin Y b), and_iff_right u]
      exact j
    by_cases v : flag m b
    · rw [(j.1 v).1, (j.1 v).2, inf_eq_left.mpr (thin X a),
        inf_eq_left.mpr (thin Y a), and_iff_left v]
      exact i
    exact ⟨fun p => (u p.1).elim, fun _ => inf_le_inf (i.2 u) (j.2 v)⟩
  | either a b i j =>
    simp only [flag, run]
    constructor
    · rintro (u | v)
      · rw [(i.1 u).1, (i.1 u).2, sup_eq_left.mpr (thin X b), sup_eq_left.mpr (thin Y b)]
        exact ⟨rfl, rfl⟩
      · rw [(j.1 v).1, (j.1 v).2, sup_eq_right.mpr (thin X a), sup_eq_right.mpr (thin Y a)]
        exact ⟨rfl, rfl⟩
    exact fun n => sup_le_sup (i.2 (fun u => n (Or.inl u))) (j.2 (fun v => n (Or.inr v)))

#print axioms obsMono
#print axioms replaceObs
#print axioms keptObs
#print axioms retained
#print axioms pruneMono
#print axioms one
#print axioms thin
#print axioms dichotomy

end Recompute
