import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A word in Pairing m encodes disjoint sets: 1 on the left, 2 on
   the right, 0 in neither. The incidence estimate is the argument
   of Kaibel and Weltge (arXiv:1307.3543, proof of Theorem 1). -/
namespace OrderedLevels
open Finset
abbrev Pairing (m : ℕ) := Fin m → Fin 3
variable {m : ℕ}

def cross (x y : Pairing m) :=
  ∑ i, if x i = 1 ∧ y i = 2 then 1 else 0

def push (s : Fin 3) (x : Pairing m) : Pairing (m+1) := Fin.cons s x

theorem step (x y : Pairing m) (s t : Fin 3) :
    cross (push s x) (push t y) = (if s = 1 ∧ t = 2 then 1 else 0) + cross x y := by
  unfold cross
  rw [Fin.sum_univ_succ]
  simp [push]

theorem noSelf (x : Pairing m) : cross x x = 0 := by
  apply sum_eq_zero
  intro i _
  exact if_neg (by omega)

theorem valid (S : Finset (Pairing m))
    (ok : ∀ x ∈ S, ∀ y ∈ S, cross x y ≠ 1) : S.card ≤ 2^m := by
  induction m with
  | zero =>
    simpa only [Fintype.card_fun,Fintype.card_fin,pow_zero] using card_le_univ S
  | succ n ih =>
    let f := fun s : Fin 3 => univ.filter (fun x : Pairing n => push s x ∈ S)
    have mem : ∀ s x, x ∈ f s ↔ push s x ∈ S := by simp [f]
    have dis : Disjoint (f 1) (f 2) := by
      apply disjoint_left.mpr
      intro x h k
      have bad := ok _ ((mem 1 x).mp h) _ ((mem 2 x).mp k)
      simp [step,noSelf] at bad
    have lower (s : Fin 3) : (f 0 ∪ f s).card ≤ 2^n := by
      apply ih
      intro x hx y hy
      have ex : ∀ z ∈ f 0 ∪ f s, ∃ u, (u = 0 ∨ u = s) ∧ push u z ∈ S := by
        intro z hz
        rcases mem_union.mp hz with h|h
        · exact ⟨0, Or.inl rfl, (mem 0 z).mp h⟩
        · exact ⟨s, Or.inr rfl, (mem s z).mp h⟩
      obtain ⟨u,hu,mx⟩ := ex x hx
      obtain ⟨v,hv,my⟩ := ex y hy
      have h := ok _ mx _ my
      have ne : ¬ (u = 1 ∧ v = 2) := by omega
      rwa [step,if_neg ne,zero_add] at h
    let g := fun s : Fin 3 => (f s).image (push s)
    have cover : S ⊆ g 0 ∪ g 1 ∪ g 2 := by
      intro x hx
      have h : x ∈ g (x 0) := by
        have eq : push (x 0) (Fin.tail x) = x := Fin.cons_self_tail x
        exact mem_image.mpr ⟨Fin.tail x,(mem _ _).mpr (eq.symm ▸ hx),eq⟩
      have cases : x 0 = 0 ∨ x 0 = 1 ∨ x 0 = 2 := by omega
      rcases cases with e|e|e <;> rw [e] at h <;> simp only [mem_union] <;> tauto
    have sizes (s : Fin 3) : (g s).card ≤ (f s).card := card_image_le
    have cap : S.card ≤ (f 0).card + (f 1).card + (f 2).card :=
      (card_le_card cover).trans ((card_union_le _ _).trans
        (Nat.add_le_add ((card_union_le _ _).trans (Nat.add_le_add (sizes 0) (sizes 1))) (sizes 2)))
    have overlap : (f 0 ∩ f 1).card + (f 0 ∩ f 2).card ≤ (f 0).card := by
      have d : Disjoint (f 0 ∩ f 1) (f 0 ∩ f 2) :=
        dis.mono (inter_subset_right) (inter_subset_right)
      rw [← card_union_of_disjoint d]
      exact card_le_card (union_subset inter_subset_left inter_subset_left)
    have a := lower 1
    have b := lower 2
    have c := card_union_add_card_inter (f 0) (f 1)
    have d := card_union_add_card_inter (f 0) (f 2)
    rw [pow_succ]
    omega

theorem few {q : ℕ} (blocks : Fin q → Finset (Pairing m))
    (ok : ∀ i, ∀ x ∈ blocks i, ∀ y ∈ blocks i, cross x y ≠ 1) :
    (univ.biUnion blocks).card ≤ q*2^m := by
  simpa only [card_univ,Fintype.card_fin] using
    card_biUnion_le_card_mul univ blocks (2^m) (fun i _ => valid _ (ok i))

variable {G I S : Type} [Fintype G]
def first (gap : ℕ → ℝ) (j : ℕ) :=
  0 < gap j ∧ ∀ l, l < j → gap l = 0

theorem uniqueFirst {gap : ℕ → ℝ} {j k : ℕ} (a : first gap j) (b : first gap k) :
    j = k := by
  rcases lt_trichotomy j k with h|h|h
  · exact False.elim (a.1.ne' (b.2 _ h))
  · exact h
  · exact False.elim (b.1.ne' (a.2 _ h))

/-- A nonnegative combination cannot cancel any earliest positive gap. -/
theorem earliest (mu : G → ℝ) (d : G → ℕ → ℝ) (level : ℕ)
    (nn : ∀ i, 0 ≤ mu i)
    (lex : ∀ i j, (∀ l, l < j → d i l = 0) → 0 ≤ d i j)
    (zero : ∀ j, j < level → ∑ i, mu i * d i j = 0) :
    0 < ∑ i, mu i * d i level ↔ ∃ i, 0 < mu i ∧ first (d i) level := by
  have vanish : ∀ j, j < level → ∀ i, 0 < mu i → d i j = 0 := by
    intro j
    induction j using Nat.strong_induction_on with
    | h j ih =>
      intro lt i hi
      have pos : ∀ a ∈ univ, 0 ≤ mu a * d a j := by
        intro a _
        rcases (nn a).eq_or_lt with h|h
        · rw [← h,zero_mul]
        · exact mul_nonneg h.le (lex a j (fun l hl => ih l hl (hl.trans lt) a h))
      have z := (sum_eq_zero_iff_of_nonneg pos).mp (zero j lt) i (mem_univ _)
      exact (mul_eq_zero.mp z).resolve_left hi.ne'
  have pos : ∀ i ∈ univ, 0 ≤ mu i * d i level := by
    intro i _
    rcases (nn i).eq_or_lt with h|h
    · rw [← h,zero_mul]
    · exact mul_nonneg h.le (lex i level (fun l hl => vanish l hl i h))
  constructor
  · intro hp
    by_contra! bad
    have hz : ∑ i, mu i * d i level = 0 := by
      apply sum_eq_zero
      intro i _
      rcases (nn i).eq_or_lt with h|h
      · rw [← h, zero_mul]
      have previous := fun l hl => vanish l hl i h
      have le : d i level ≤ 0 := not_lt.mp fun lt => bad i h ⟨lt, previous⟩
      rw [le_antisymm le (lex i level previous),mul_zero]
    exact hp.ne' hz
  · rintro ⟨i,hp,f⟩
    exact sum_pos' pos ⟨i,mem_univ i,mul_pos hp f.1⟩

/-- The little grid has all the high-side directions on its selected
    cones. This is its exact signed coefficient identity at one group. -/
theorem marker (r z : ℝ) : z - r*z + (r*(r-1)/2)*(2*z) = (1-r)^2*z := by ring

/-- If every tuple had a cheap witness somewhere, delete its selected
    coordinate and store its rank in a short list for that slice. -/
theorem simultaneous [Fintype I] [DecidableEq I] [Fintype S] [Nonempty S]
    {q : ℕ} (room : Fintype.card I * Fintype.card G * q < Fintype.card S)
    (cheap : (I → S) → I → G → Prop) (bucket : (I → S) → I → G → Finset S)
    (small : ∀ f i g, (bucket f i g).card ≤ q)
    (hit : ∀ f i g, cheap f i g → ∀ z, f i ∈ bucket (Function.update f i z) i g) :
    ∃ f, ∀ i g, ¬ cheap f i g := by
  classical
  by_contra! bad
  choose level gate badAt using bad
  have bounds (f : I → S) (i : I) (g : G) :
      Fintype.card ↥(bucket f i g) ≤ Fintype.card (Fin q) := by
    simpa only [Fintype.card_coe,Fintype.card_fin] using small f i g
  let enc (f : I → S) (i : I) (g : G) : ↥(bucket f i g) ↪ Fin q :=
    Classical.choice (Function.Embedding.nonempty_of_card_le (bounds f i g))
  let code : (I → S) × S → (I → S) × ((I × G) × Fin q) :=
    fun ⟨f,z⟩ => (Function.update f (level f) z, ((level f, gate f),
      enc _ _ _ ⟨f (level f),hit _ _ _ (badAt f) z⟩))
  have inj : Function.Injective code := by
    let restore (f : I → S) (i : I) (g : G) (t : Fin q) : S :=
      if h : ∃ x, enc f i g x = t then (Classical.choose h).val else Classical.arbitrary S
    have readBack (f : I → S) (i : I) (g : G) (x : ↥(bucket f i g)) :
        restore f i g (enc f i g x) = x.val := by
      unfold restore
      have h : ∃ y, enc f i g y = enc f i g x := ⟨x,rfl⟩
      rw [dif_pos h]
      exact congrArg Subtype.val ((enc f i g).injective (Classical.choose_spec h))
    let decode : (I → S) × ((I × G) × Fin q) → (I → S) × S :=
      fun ⟨f,((i,g),t)⟩ => (Function.update f i (restore f i g t), f i)
    apply Function.LeftInverse.injective (g := decode)
    rintro ⟨f,z⟩
    simp [decode,code,readBack]
  have le := Fintype.card_le_of_injective code inj
  simp only [Fintype.card_prod,Fintype.card_fin] at le
  exact (Nat.not_lt_of_ge le) (Nat.mul_lt_mul_of_pos_left room Fintype.card_pos)

def reading (y s : ℝ) := 2 * max (y+s) 0 - max (y+2*s) 0

theorem root (y s : ℝ) (p : 0 < y+s) (q : 0 < y+2*s) : reading y s = y := by
  unfold reading
  rw [max_eq_left p.le, max_eq_left q.le]
  ring

theorem other (y s : ℝ) (p : y+s < 0) (q : y+2*s < 0) : reading y s = 0 := by
  unfold reading
  rw [max_eq_right p.le, max_eq_right q.le]
  ring

theorem pairCoefficient (a b : ℤ) : 2*a-2*b ≠ 1 ∧ 2*a-2*b ≠ -1 := by
  omega

#print axioms valid
#print axioms few
#print axioms uniqueFirst
#print axioms earliest
#print axioms marker
#print axioms simultaneous
#print axioms root
#print axioms other
#print axioms pairCoefficient
end OrderedLevels
