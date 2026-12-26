import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Nat.Find

/-! The good pivotal events yield a separator, or the section fails preservation.
Relations are used only on the specified vertex sets. The example in the text
uses simple undirected relations throughout. -/
namespace PinnedSections
open Finset
open scoped Classical

abbrev Rel (V : Type) := V → V → Prop
def Complete (V : Type) : Rel V := fun x y => x ≠ y
def Hom {V W : Type} (A : Rel V) (B : Rel W) :=
  ∃ f : V → W, ∀ x y, A x y → B (f x) (f y)

variable {V : Type}

/-- Only the relations in the input domain (here, simple graphs) matter. -/
def Preserves (domain F : Rel V → Prop) := ∀ A B,
  domain A → domain B → Hom A B → F A → F B

def Pass (domain F : Rel V → Prop) (k : ℕ) :=
  ∀ B, domain B → Hom (Complete (Fin k)) B → F B

def Separates (domain F : Rel V → Prop) (k : ℕ) :=
  Pass domain F k ∧ ∀ B, domain B → Hom B (Complete (Fin (k-1))) → ¬ F B

theorem pass_of_colour {domain F : Rel V → Prop} (mono : Preserves domain F)
    {A : Rel V} (dom : domain A) (yes : F A) {b : ℕ}
    (col : Hom A (Complete (Fin b))) : Pass domain F b := by
  intro B db clique
  obtain ⟨c, hc⟩ := col
  obtain ⟨f, hf⟩ := clique
  exact mono A B dom db ⟨fun x => f (c x), fun x y h => hf _ _ (hc x y h)⟩ yes

theorem threshold {domain F : Rel V → Prop} (mono : Preserves domain F)
    {A B : Rel V} (da : domain A) (db : domain B)
    (no : ¬ F A) (yes : F B) {a b : ℕ}
    (clique : Hom (Complete (Fin a)) A) (col : Hom B (Complete (Fin b))) :
    ∃ k, a < k ∧ k ≤ b ∧ Separates domain F k := by
  have ex : ∃ k, Pass domain F k := ⟨b, pass_of_colour mono db yes col⟩
  let k := Nat.find ex
  have pass : Pass domain F k := Nat.find_spec ex
  have lt : a < k := by
    by_contra! le
    obtain ⟨f, hf⟩ := clique
    apply no
    refine pass A da ⟨fun i => f (Fin.castLE le i), ?_⟩
    intro i j ne
    apply hf
    exact fun eq => ne (Fin.castLE_injective le eq)
  refine ⟨k, lt, Nat.find_min' ex (pass_of_colour mono db yes col), pass, ?_⟩
  intro H dh hcol trueH
  have under : k - 1 < k := by omega
  exact Nat.find_min ex under (pass_of_colour mono dh trueH hcol)

/-- Use the joint probability space of a tree assignment, an edge index
and a full graph. The two relations are obtained by fixing that edge. -/
theorem mass {Ω : Type} [Fintype Ω] (weight : Ω → ℝ) (nn : ∀ i, 0 ≤ weight i)
    (domain : Rel V → Prop) (F : Ω → Rel V → Prop)
    (A B : Ω → Rel V) (good : Ω → Prop) {a b : ℕ}
    (dom : ∀ i, domain (A i) ∧ domain (B i))
    (typical : ∀ i, good i → Hom (Complete (Fin a)) (A i) ∧
      Hom (B i) (Complete (Fin b))) :
    (∑ i, if ¬ F i (A i) ∧ F i (B i) then weight i else 0) -
      (∑ i, if good i then 0 else weight i) ≤
    ∑ i, if Preserves domain (F i) → ∃ k, a < k ∧ k ≤ b ∧ Separates domain (F i) k
         then weight i else 0 := by
  rw [← sum_sub_distrib]
  apply sum_le_sum
  intro i _
  by_cases piv : ¬ F i (A i) ∧ F i (B i)
  · rw [if_pos piv]
    by_cases ok : good i
    · have prop : Preserves domain (F i) →
          ∃ k, a < k ∧ k ≤ b ∧ Separates domain (F i) k := fun h =>
        threshold h (dom i).1 (dom i).2 piv.1 piv.2 (typical i ok).1 (typical i ok).2
      rw [if_pos ok, sub_zero, if_pos prop]
    · rw [if_neg ok, sub_self]
      split <;> simp [nn i]
  · rw [if_neg piv]
    split <;> split <;> simp [nn i]

/-- Disjoint union joined to a common set of filler vertices. -/
def joined {T : Type} (L : Type) (G : T → Rel V) : Rel (L ⊕ T × V)
  | .inl x, .inl y => x ≠ y
  | .inl _, .inr _ | .inr _, .inl _ => True
  | .inr (i,x), .inr (j,y) => i = j ∧ G i x y

theorem join_yes {T W : Type} (L : Type) {G : T → Rel V} {i : T}
    (hit : Hom (Complete W) (G i)) :
    Hom (Complete (L ⊕ W)) (joined L G) := by
  obtain ⟨f, hf⟩ := hit
  refine ⟨Sum.map id (fun x => (i, f x)), ?_⟩
  intro x y ne
  cases x with
  | inl x =>
    cases y with
    | inl y => exact fun e => ne (congrArg Sum.inl e)
    | inr _ => trivial
  | inr x =>
    cases y with
    | inl _ => trivial
    | inr y => exact ⟨rfl, hf x y (fun e => ne (congrArg Sum.inr e))⟩

theorem join_no {T W : Type} (L : Type) {G : T → Rel V}
    (miss : ∀ i, Hom (G i) (Complete W)) :
    Hom (joined L G) (Complete (L ⊕ W)) := by
  let c := fun i => Classical.choose (miss i)
  refine ⟨Sum.map id (fun p => c p.1 p.2), ?_⟩
  rintro (x | ⟨i,x⟩) (y | ⟨j,y⟩) edge
  · exact fun e => edge (Sum.inl.inj e)
  · simp [Complete]
  · simp [Complete]
  · obtain ⟨rfl, h⟩ := edge
    exact fun e => Classical.choose_spec (miss i) x y h (Sum.inr.inj e)

/-- One OR split on a promise. Only the first negated signal needs the
monotonicity property expressed by persists. -/
theorem split_or {X : Type} (valid f : X → Prop) (z : X) (vz : valid z) (fz : ¬ f z)
    (g : X → X → Prop) (W : X → X → Prop → Prop)
    (persists : ∀ x y, g x z → g x y)
    (correct : ∀ x y, valid x → valid y → (W x y (¬g x y) ↔ f x ∨ f y)) :
    (∃ x, valid x ∧ ¬f x ∧ ∀ y, valid y → (W x y False ↔ f y)) ∨
    (∀ x, valid x → (g x z ∨ W x z True ↔ f x)) := by
  by_cases hit : ∃ x, valid x ∧ ¬ f x ∧ g x z
  · obtain ⟨x, vx, loss, on⟩ := hit
    left
    refine ⟨x, vx, loss, ?_⟩
    intro y vy
    simpa [loss, persists x y on] using correct x y vx vy
  · right
    intro x vx
    by_cases on : g x z
    · have win : f x := by
        by_contra loss
        exact hit ⟨x, vx, loss, on⟩
      simp [on, win]
    · simpa [on, fz] using correct x z vx vz

#print axioms threshold
#print axioms mass
#print axioms join_yes
#print axioms join_no
#print axioms split_or
end PinnedSections
