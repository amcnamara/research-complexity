import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Group.Defs
import Mathlib.Order.Monotone.Basic

/-! Row relations suffice. For simple undirected graphs use each edge
in both orientations. The block construction supplies Step. -/
namespace Codegree
open Finset
abbrev Graph (V : Type) := V → Finset V
variable {V : Type} [DecidableEq V] {X Y : Graph V} {τ : ℕ}

def num (G : Graph V) (x y : V) := (G x ∩ G y).card

/-- One replacement pays for a lost common neighbor. -/
theorem replace (x y b u : V)
    (keep : ∀ z ∈ X x ∩ X y, z ≠ b → z ∈ Y x ∩ Y y)
    (fresh : u ∉ X x ∩ X y) (new : u ∈ Y x ∩ Y y) :
    num X x y ≤ num Y x y := by
  let A := X x ∩ X y
  let B := Y x ∩ Y y
  let f := fun z => if z = b then u else z
  have sub : A.image f ⊆ B := by
    intro z hz
    obtain ⟨w, h, rfl⟩ := mem_image.mp hz
    by_cases e : w = b
    · simpa [f, e, B] using new
    simpa [f, e, B] using keep w h e
  have inj : Set.InjOn f A := by
    intro i hi j hj eq
    unfold f at eq
    split at eq <;> split at eq
    · exact ‹i = b›.trans ‹j = b›.symm
    · exact (fresh (eq.symm ▸ hj)).elim
    · exact (fresh (eq ▸ hi)).elim
    exact eq
  exact (card_image_of_injOn inj).symm.le.trans (card_le_card sub)

def peel (t : ℕ) (G : Graph V) : Graph V :=
  fun x => (G x).filter (fun y => t ≤ num G x y)

theorem mono (t : ℕ) : Monotone (peel (V := V) t) := by
  intro G H le x y h
  obtain ⟨e, count⟩ := mem_filter.mp h
  exact mem_filter.mpr ⟨le x e, count.trans (card_le_card (inter_subset_inter (le x) (le y)))⟩

structure Step (G H : Graph V) (r : ℕ) : Prop where
  old : ∀ x y, y ∈ G x → r ≤ num G x y
  new : ∀ x y, y ∈ H x → r ≤ num H x y
  lost : ∀ x y, y ∈ G x → y ∉ H x → num G x y ≤ r
  persist : ∀ x y, y ∈ G x → y ∈ H x → num G x y ≤ num H x y

def Cert (p : Prop) (G H U W : Graph V) : Prop :=
  (p → U = G ∧ W = H) ∧ (¬p → U ≤ W)

theorem intact (t : ℕ) (pass : t ≤ τ)
    (ok : ∀ x y, y ∈ X x → τ ≤ num X x y) : peel t X = X := by
  funext x
  ext y
  exact mem_filter.trans ⟨And.left, fun e => ⟨e, pass.trans (ok x y e)⟩⟩

theorem step (h : Step X Y τ) (t : ℕ) :
    Cert (t ≤ τ) X Y (peel t X) (peel t Y) := by
  refine ⟨fun p => ⟨intact t p h.old, intact t p h.new⟩, ?_⟩
  intro large x y hy
  obtain ⟨edge, count⟩ := mem_filter.mp hy
  have now : y ∈ Y x := by
    by_contra gone
    exact large (count.trans (h.lost x y edge gone))
  exact mem_filter.mpr ⟨now, count.trans (h.persist x y edge now)⟩

inductive Expr
  | raw
  | next (e : Expr) (t : ℕ)
  | both (a b : Expr)
  | either (a b : Expr)

def flag (r : ℕ) : Expr → Prop
  | .raw => True
  | .next e t => flag r e ∧ t ≤ r
  | .both a b => flag r a ∧ flag r b
  | .either a b => flag r a ∨ flag r b

def run (G : Graph V) : Expr → Graph V
  | .raw => G
  | .next e t => peel t (run G e)
  | .both a b => run G a ⊓ run G b
  | .either a b => run G a ⊔ run G b

theorem thin (G : Graph V) (e : Expr) : run G e ≤ G := by
  induction e with
  | raw => exact le_rfl
  | next e t ih =>
    rw [run]
    exact le_trans (fun x _ hy => (mem_filter.mp hy).1) ih
  | both a b i _ => exact inf_le_of_left_le i
  | either a b i j => exact sup_le i j

theorem dichotomy (h : Step X Y τ) (e : Expr) :
    Cert (flag τ e) X Y (run X e) (run Y e) := by
  classical
  induction e with
  | raw => exact ⟨fun _ => ⟨rfl, rfl⟩, fun n => (n trivial).elim⟩
  | next e t i =>
    simp only [flag, run]
    by_cases a : flag τ e
    · rw [(i.1 a).1, (i.1 a).2, and_iff_right a]
      exact step h t
    exact ⟨fun p => (a p.1).elim, fun _ => mono t (i.2 a)⟩
  | both a b i j =>
    simp only [flag, run]
    by_cases u : flag τ a
    · rw [(i.1 u).1, (i.1 u).2, inf_eq_right.mpr (thin X b),
        inf_eq_right.mpr (thin Y b), and_iff_right u]
      exact j
    by_cases v : flag τ b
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

/-- Local estimate for summing position-specific score differences. -/
theorem transfer {A : Type} [AddZeroClass A] [Preorder A]
    (h : Step X Y τ) (e : Expr) (f : Graph V → A) (inc : Monotone f)
    (change : A) (raw : f X + change ≤ f Y) [Decidable (flag τ e)] :
    f (run X e) + (if flag τ e then change else 0) ≤ f (run Y e) := by
  have c := dichotomy h e
  by_cases p : flag τ e
  · rw [(c.1 p).1, (c.1 p).2, if_pos p]
    exact raw
  rw [if_neg p, add_zero]
  exact inc (c.2 p)

#print axioms replace
#print axioms mono
#print axioms intact
#print axioms step
#print axioms thin
#print axioms dichotomy
#print axioms transfer
end Codegree
