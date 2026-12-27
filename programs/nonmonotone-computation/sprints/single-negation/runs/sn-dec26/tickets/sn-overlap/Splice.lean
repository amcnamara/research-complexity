import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Set.Basic

/-!
All selector-zero proofs read the zero selector and no other selector,
since the producer requires selection. Work with their data supports.
A proof can repeat any data label arbitrarily.
-/
namespace SupportOverlap

open Finset
variable {I A P : Type}

def splice (S W : Set I) (x y : I → A) (i : I) : Set A :=
  {a | (i ∈ S ∧ a = x i) ∨ (i ∈ W ∧ a = y i)}

def word (x : I → A) (i : I) : Set A := {x i}

/-- The only code assumption is uniqueness on the outside coordinates.
Pure splices must be in the code because the producer computes B exactly. -/
theorem agreement {S W : Set I} (cover : ∀ i, i ∈ S ∨ i ∈ W)
    {code : (I → A) → Prop} {x y : I → A} (cy : code y)
    (unique : ∀ a b, code a → code b → (∀ i ∈ W, a i = b i) → a = b)
    (sound : ∀ z, splice S W x y = word z → code z)
    (same : ∀ i ∈ S, i ∈ W → x i = y i) :
    ∀ i ∈ S, x i = y i := by
  classical
  let z : I → A := fun i => if i ∈ W then y i else x i
  have right : ∀ i ∈ W, z i = y i := fun i h => if_pos h
  have left : ∀ i ∈ S, x i = z i := by
    intro i hi
    by_cases hw : i ∈ W
    · exact (same i hi hw).trans (right i hw).symm
    · exact (if_neg hw).symm
  have pure : splice S W x y = word z := by
    funext i
    ext a
    change ((i ∈ S ∧ a = x i) ∨ (i ∈ W ∧ a = y i)) ↔ a = z i
    constructor
    · rintro (⟨hi, rfl⟩ | ⟨hi, rfl⟩)
      · exact left i hi
      · exact (right i hi).symm
    · rintro rfl
      rcases cover i with hi | hi
      · exact Or.inl ⟨hi, (left i hi).symm⟩
      · exact Or.inr ⟨hi, right i hi⟩
  have eq := unique z y (sound z pure) cy right
  exact fun i hi => (left i hi).trans (congrFun eq i)

def target (c : A → A → ℕ) (t : ℕ) (u : I → Set A) : Prop :=
  (∀ i, (u i).Nonempty) ∧
  ∃ (T : Finset I) (a b : I → A), T.card = t ∧
    (∀ i ∈ T, a i ∈ u i ∧ b i ∈ u i ∧ a i ≠ b i) ∧
    (∑ i ∈ T, c (a i) (b i)) % 2 = 1

def oddPair (c : A → A → ℕ) (J : Finset I) (x y : I → A) : Prop :=
  (∀ i ∈ J, x i ≠ y i) ∧ (∑ i ∈ J, c (x i) (y i)) % 2 = 1

variable {S W : Set I} {J : Finset I} {x y : I → A} {c : A → A → ℕ}

theorem distinct {i : I} {a b : A} (ha : a ∈ splice S W x y i)
    (hb : b ∈ splice S W x y i) (h : a ≠ b) :
    i ∈ S ∧ i ∈ W ∧ ((a = x i ∧ b = y i) ∨ (a = y i ∧ b = x i)) := by
  rcases ha with ⟨s, ax⟩ | ⟨w, ay⟩ <;> rcases hb with ⟨s', bx⟩ | ⟨w', by'⟩
  · exact False.elim (h (ax.trans bx.symm))
  · exact ⟨s, w', Or.inl ⟨ax, by'⟩⟩
  · exact ⟨s', w, Or.inr ⟨ay, bx⟩⟩
  · exact False.elim (h (ay.trans by'.symm))

/-- Any true subinput must use exactly the whole support. Its pair
choices have the prescribed parity even if their orders differ. -/
theorem minimal (sym : ∀ a b, c a b = c b a)
    (fixed : ∀ i ∈ S, i ∈ W → i ∉ J → x i = y i)
    {u : I → Set A} (sub : u ≤ splice S W x y) (hit : target c J.card u) :
    u = splice S W x y ∧ oddPair c J x y := by
  classical
  obtain ⟨occ, T, a, b, sz, pair, odd⟩ := hit
  have two (i) (hi : i ∈ T) :=
    distinct (sub i (pair i hi).1) (sub i (pair i hi).2.1) (pair i hi).2.2
  have neq (i) (hi : i ∈ T) : x i ≠ y i := by
    intro eq
    apply (pair i hi).2.2
    rcases (two i hi).2.2 with ⟨h, g⟩ | ⟨h, g⟩
    · exact h.trans (eq.trans g.symm)
    · exact h.trans (eq.symm.trans g.symm)
  have contained : T ⊆ J := by
    intro i hi
    by_contra hn
    exact neq i hi (fixed i (two i hi).1 (two i hi).2.1 hn)
  have eq := Finset.eq_of_subset_of_card_le contained sz.ge
  subst T
  refine ⟨le_antisymm sub ?_, neq, ?_⟩
  · intro i v hv
    obtain ⟨w, hw⟩ := occ i
    by_cases j : i ∈ J
    · have ha := (pair i j).1
      have hb := (pair i j).2.1
      rcases (two i j).2.2 with ⟨p, q⟩ | ⟨p, q⟩
      · rw [p] at ha
        rw [q] at hb
        rcases hv with ⟨_, rfl⟩ | ⟨_, rfl⟩
        · exact ha
        · exact hb
      · rw [p] at ha
        rw [q] at hb
        rcases hv with ⟨_, rfl⟩ | ⟨_, rfl⟩
        · exact hb
        · exact ha
    · have e : v = w := by
        by_contra ne
        obtain ⟨s, o, h⟩ := distinct hv (sub i hw) ne
        have f := fixed i s o j
        apply ne
        rcases h with ⟨p, q⟩ | ⟨p, q⟩
        · exact p.trans (f.trans q.symm)
        · exact p.trans (f.symm.trans q.symm)
      exact e.symm ▸ hw
  · have eqsum : (∑ i ∈ J, c (a i) (b i)) = ∑ i ∈ J, c (x i) (y i) := by
      apply Finset.sum_congr rfl
      intro i hi
      rcases (two i hi).2.2 with ⟨p, q⟩ | ⟨p, q⟩
      · rw [p, q]
      · rw [p, q, sym (y i)]
    rwa [eqsum] at odd

/-- Exact realization and support consistency force the entire submatrix.
The witness supplied by exactness may be a different complete proof. -/
theorem forced_matrix (sym : ∀ a b, c a b = c b a)
    (cover : ∀ i, i ∈ S ∨ i ∈ W)
    (inside : ∀ i ∈ J, i ∈ S ∧ i ∈ W)
    (fixed : ∀ i ∈ S, i ∈ W → i ∉ J → x i = y i)
    (support : P → I → Set A) (L : P → Prop)
    (same : ∀ a b, support a = support b → L a → L b)
    (exactness : ∀ u, (∃ p, L p ∧ support p ≤ u) ↔ target c J.card u)
    (p : P) (sp : support p = splice S W x y) :
    L p ↔ oddPair c J x y := by
  constructor
  · intro hp
    have tr := (exactness _).mp ⟨p, hp, sp.le⟩
    exact (minimal sym fixed le_rfl tr).2
  · rintro ⟨ne, odd⟩
    have tr : target c J.card (splice S W x y) := by
      refine ⟨?_, J, x, y, rfl, ?_, odd⟩
      · intro i
        rcases cover i with s | w
        · exact ⟨x i, Or.inl ⟨s, rfl⟩⟩
        · exact ⟨y i, Or.inr ⟨w, rfl⟩⟩
      · intro i h
        exact ⟨Or.inl ⟨(inside i h).1, rfl⟩, Or.inr ⟨(inside i h).2, rfl⟩, ne i h⟩
    obtain ⟨q, hq, sub⟩ := (exactness _).mpr tr
    have trueq := (exactness _).mp ⟨q, hq, le_rfl⟩
    exact same q p ((minimal sym fixed sub trueq).1.trans sp.symm) hq

#print axioms agreement
#print axioms minimal
#print axioms forced_matrix
end SupportOverlap
