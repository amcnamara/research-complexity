import Parity
import Mathlib.Data.Finset.Prod

/-! Integer certificates with two observed residuals per term. -/
namespace Pointers
open Residual Finset
variable {t : ℕ}

def H (A : Finset (Fin t)) (z : Tag t) (x : Input t) : ℤ :=
  ∏ i ∈ A, h (z i) (readAt x z i)

def Reads (w z : Tag t) (S : Finset (Fin t)) (f : Input t → ℤ) : Prop :=
  ∀ x y, readAt x w = readAt y w → readAt x z = readAt y z →
    (∀ i ∈ S, x.2 i = y.2 i) → f x = f y

theorem permitted {w : Tag t} {x : Input t} (ok : Valid x w) (A : Finset (Fin t)) :
    H A w x = 1 := by
  apply prod_eq_one
  intro i _
  specialize ok i
  by_cases a : w i = (fun _ => false)
  · have b : readAt x w i ≠ 0 := fun he => (ok.mpr he) a
    simp [h, a, b]
  · have hz : (0 : Q) ≠ (0,1) := by decide
    simp [h, a, ok.mp a, hz]

/-- A translation supported on row i that vanishes on both observed tags
but can add an arbitrary pair of bits at the third tag there. -/
def SingleRow (i : Fin t) (x : Input t) : Prop :=
  ∀ l, l ≠ i → x.1 l = 0 ∧ x.2 l = 0

theorem sparse (i j : Fin t) (k : Fin 3) (w : Tag t) (d : Q) :
    SingleRow i (change i j k w d) := by
  intro l hl
  constructor
  · simp [change, hl]
  · funext m n
    simp [change, hl]

theorem separate (w z u : Tag t) (i j m : Fin t) (k n : Fin 3)
    (ij : i ≠ j) (im : i ≠ m) (a : u j k ≠ w j k) (b : u m n ≠ z m n) (d : Q) :
    ∃ y : Input t, SingleRow i y ∧ readAt y w = 0 ∧ readAt y z = 0 ∧
      readAt y u i = d := by
  by_cases c : z j k = w j k
  · refine ⟨change i j k w d, sparse _ _ _ _ _, ?_, ?_, ?_⟩
    · funext l; simp [change_read i j ij]
    · funext l; simp [change_read i j ij, c]
    · simp [change_read i j ij, a]
  by_cases e : z m n = w m n
  · refine ⟨change i m n w d, sparse _ _ _ _ _, ?_, ?_, ?_⟩
    · funext l; simp [change_read i m im]
    · funext l; simp [change_read i m im, e]
    · rw [e] at b
      simp [change_read i m im, b]
  have same : u m n = w m n := by
    cases f : u m n <;> cases g : z m n <;> cases k' : w m n <;> simp_all
  refine ⟨change i j k w d + change i m n w (-d), ?_, ?_, ?_, ?_⟩
  · intro l hl
    simp [(sparse i j k w d l hl).1, (sparse i j k w d l hl).2,
      (sparse i m n w (-d) l hl).1, (sparse i m n w (-d) l hl).2]
  · funext l; simp [read_add, change_read i j ij, change_read i m im]
  · funext l
    by_cases hi : l = i <;>
      simp [read_add, change_read i j ij, change_read i m im, c, e, hi]
  · simp [read_add, change_read i j ij, change_read i m im, a, same]

theorem other (i l : Fin t) (y : Input t) (hy : SingleRow i y) (hl : l ≠ i)
    (x : Input t) (z : Tag t) : readAt (x+y) z l = readAt x z l := by
  rw [read_add]
  simp [readAt, (hy l hl).1, (hy l hl).2]

theorem cancel (A : Finset (Fin t)) (i : Fin t) (hi : i ∈ A) (u : Tag t)
    (g : Input t → ℤ) (move : ∀ d : Q, ∃ y : Input t, SingleRow i y ∧
    readAt y u i = d ∧ ∀ x, g (x+y) = g x) : ∑ x, H A u x * g x = 0 := by
  choose y hy hit fixed using move
  let p (x : Input t) := H A u x * g x
  have fiber (x : Input t) : ∑ d, p (x + y d) = 0 := by
    have eq (d : Q) : p (x + y d) =
        h (u i) (readAt x u i + d) * H (A.erase i) u x * g x := by
      unfold p H
      rw [fixed, ← mul_prod_erase _ _ hi, read_add, hit]
      congr 2
      apply prod_congr rfl
      intro l hl
      rw [other i l _ (hy d) (mem_erase.mp hl).1]
    simp_rw [eq]
    have hz : ∑ d, h (u i) (readAt x u i + d) = 0 :=
      (Equiv.sum_comp (Equiv.addLeft (readAt x u i)) (h (u i))).trans (centered _)
    rw [← sum_mul, ← sum_mul, hz, zero_mul, zero_mul]
  have hzero : ∑ d : Q, ∑ x, p (x + y d) = 0 := by
    rw [sum_comm]
    exact sum_eq_zero fun x _ => fiber x
  have perm (d : Q) : ∑ x, p (x + y d) = ∑ x, p x :=
    Equiv.sum_comp (Equiv.addRight (y d)) p
  simp_rw [perm] at hzero
  have hcard : Fintype.card Q = 4 := by simp [Q, Fintype.card_prod, ZMod.card]
  simp [sum_const, hcard] at hzero
  exact hzero


theorem outside {A C S : Finset (Fin t)} (disj : Disjoint A C)
    (big : S.card + 2 < A.card) {w z u : Tag t} (ne : u ∉ ({w,z} : Finset (Tag t)))
    (v : Tag t) {f : Input t → ℤ} (hf : Reads w z S f) :
    ∑ x, H A u x * H C v x * f x = 0 := by
  simp only [mem_insert, mem_singleton, not_or] at ne
  obtain ⟨j, hj⟩ := Function.ne_iff.mp ne.1
  obtain ⟨k, hk⟩ := Function.ne_iff.mp hj
  obtain ⟨m, hm⟩ := Function.ne_iff.mp ne.2
  obtain ⟨n, hn⟩ := Function.ne_iff.mp hm
  have ex : ∃ i ∈ A, i ∉ insert j (insert m S) := by
    by_contra no
    have hc : A.card ≤ (insert j (insert m S)).card :=
      card_le_card fun i h => Classical.byContradiction fun e => no ⟨i,h,e⟩
    have h1 := card_insert_le j (insert m S)
    have h2 := card_insert_le m S
    omega
  obtain ⟨i,hi,hi'⟩ := ex
  simp only [mem_insert, not_or] at hi'
  simp_rw [mul_assoc]
  apply cancel A i hi u
  intro d
  obtain ⟨y, hy, hw, hz, hu⟩ := separate w z u i j m k n hi'.1 hi'.2.1 hk hn d
  refine ⟨y, hy, hu, ?_⟩
  intro x
  have fg : f (x+y) = f x := by
    apply hf
    · funext l; simp [read_add, hw]
    · funext l; simp [read_add, hz]
    · intro l hl
      have e : l ≠ i := fun a => hi'.2.2 (a ▸ hl)
      simp [(hy l e).2]
  rw [fg]
  congr 1
  apply prod_congr rfl
  intro l hl
  have e : l ≠ i := fun a => disjoint_left.mp disj hi (a ▸ hl)
  rw [other i l _ hy e]

theorem mean_zero {A C : Finset (Fin t)} (disj : Disjoint A C)
    (ha : A.Nonempty) (u v : Tag t) :
    ∑ x, H A u x * H C v x = 0 := by
  obtain ⟨i,hi⟩ := ha
  apply cancel A i hi u
  intro d
  let y : Input t := (fun l => if l = i then d else 0, 0)
  have hy : SingleRow i y := by intro l hl; simp [y, hl]
  refine ⟨y, hy, by simp [y, readAt], ?_⟩
  intro x
  apply prod_congr rfl
  intro l hl
  have e : l ≠ i := fun a => disjoint_left.mp disj hi (a ▸ hl)
  rw [other i l _ hy e]

def pair (A C : Finset (Fin t)) (p : Tag t × Tag t) (x : Input t) : ℤ :=
  if p.1 = p.2 then 0 else H A p.1 x * H C p.2 x

def D (A C : Finset (Fin t)) (U : Finset (Tag t)) (x : Input t) : ℤ :=
  2 - (∑ u ∈ U, H A u x) - (∑ u ∈ U, H C u x) + ∑ p ∈ U ×ˢ U, pair A C p x

theorem reduce2 (A C : Finset (Fin t)) (w z : Tag t) (x : Input t) (hv : Valid x w) :
    D A C {w,z} x = 0 := by
  by_cases e : w = z
  · subst z; simp [D, pair, permitted hv]
  · simp [D, sum_product, pair, permitted hv, e, Ne.symm e]
    omega

theorem reduce_sum {α X : Type} [Fintype X] (g : α → X → ℤ) (f : X → ℤ)
    {U T : Finset α} (sub : U ⊆ T)
    (van : ∀ u ∉ U, ∑ x, g u x * f x = 0) :
    (∑ x, (∑ u ∈ T, g u x) * f x) = ∑ x, (∑ u ∈ U, g u x) * f x := by
  simp only [sum_mul]
  rw [sum_comm, sum_comm (s := (univ : Finset X)) (t := U)]
  exact (sum_subset sub (fun u _ hu => van u hu)).symm


theorem orthogonal {A C S : Finset (Fin t)} (disj : Disjoint A C)
    (ha : S.card + 2 < A.card) (hc : S.card + 2 < C.card)
    {w z : Tag t} {f : Input t → ℤ} (hf : Reads w z S f)
    (hv : ∀ x, f x ≠ 0 → Valid x w) :
    ∑ x, D A C univ x * f x = 0 := by
  let U : Finset (Tag t) := {w,z}
  have sub : U ⊆ univ := subset_univ _
  have single (J : Finset (Fin t)) (hj : S.card + 2 < J.card) :
      ∀ u ∉ U, ∑ x, H J u x * f x = 0 := by
    intro u hu
    simpa [H] using outside (C := ∅) (by simp) hj hu w hf
  have both : ∀ p ∉ U ×ˢ U, ∑ x, pair A C p x * f x = 0 := by
    rintro ⟨u,v⟩ h
    by_cases e : u = v
    · simp [pair, e]
    by_cases hu : u ∈ U
    · have hnv : v ∉ U := fun h' => h (mem_product.mpr ⟨hu,h'⟩)
      simp only [pair, if_neg e]
      simp_rw [mul_comm (H A u _) (H C v _)]
      exact outside disj.symm hc hnv u hf
    · simpa only [pair, if_neg e] using outside disj ha hu v hf
  have hzero : ∑ x, D A C U x * f x = 0 := by
    apply sum_eq_zero
    intro x _
    by_cases h : f x = 0
    · rw [h, mul_zero]
    · rw [reduce2 A C w z x (hv x h), zero_mul]
  rw [← hzero]
  simp only [D, add_mul, sub_mul, sum_add_distrib, sum_sub_distrib]
  rw [reduce_sum _ f sub (single A ha), reduce_sum _ f sub (single C hc),
    reduce_sum _ f (product_subset_product sub sub) both]

theorem total {A C : Finset (Fin t)} (disj : Disjoint A C)
    (ha : A.Nonempty) (hc : C.Nonempty) :
    ∑ x, D A C univ x = (Fintype.card (Input t) : ℤ) * 2 := by
  have single (J : Finset (Fin t)) (hj : J.Nonempty) :
      (∑ x, ∑ u, H J u x) = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    intro u _
    simpa [H] using mean_zero (C := ∅) (by simp) hj u u
  have both : (∑ x, ∑ p ∈ (univ : Finset (Tag t)) ×ˢ univ, pair A C p x) = 0 := by
    rw [sum_comm]
    apply sum_eq_zero
    rintro ⟨u,v⟩ _
    by_cases e : u = v
    · simp [pair,e]
    · simpa [pair,e] using mean_zero disj ha u v
  simp only [D, sum_add_distrib, sum_sub_distrib]
  rw [both, single A ha, single C hc]
  simp

/-- Apply to signed incidences refined to a pair of pointer transcripts.
Each refined term may see both full residuals, and at most 2q rows jointly. -/
theorem pointer_bound {L : Type} [Fintype L] (q : ℕ) (w z : L → Tag t)
    (S : L → Finset (Fin t)) (f : L → Input t → ℤ)
    (budget : ∀ l, (S l).card ≤ 2*q)
    (hf : ∀ l, Reads (w l) (z l) (S l) (f l))
    (hv : ∀ l x, f l x ≠ 0 → Valid x (w l))
    (balance : ∀ x, ∑ l, f l x = 1) :
    t ≤ 4*q+5 := by
  by_contra h
  have hcard : 2*q+3 ≤ (univ : Finset (Fin t)).card := by simp; omega
  obtain ⟨A, _, ha⟩ := exists_subset_card_eq hcard
  have hc : 2*q+3 ≤ Aᶜ.card := by rw [card_compl, Fintype.card_fin]; omega
  have hd : Disjoint A Aᶜ := disjoint_left.mpr fun _ h1 h2 => (mem_compl.mp h2) h1
  have zeroSum (l : L) : ∑ x, D A Aᶜ univ x * f l x = 0 := by
    have hs := budget l
    exact orthogonal hd (by omega) (by omega) (hf l) (hv l)
  have hz : ∑ x, ∑ l, D A Aᶜ univ x * f l x = 0 := by
    rw [sum_comm]
    exact sum_eq_zero fun l _ => zeroSum l
  simp_rw [← mul_sum, balance, mul_one] at hz
  rw [total hd (card_pos.mp (by omega)) (card_pos.mp (by omega))] at hz
  have hn : (Fintype.card (Input t) : ℤ) ≠ 0 := Nat.cast_ne_zero.mpr Fintype.card_pos.ne'
  omega

#print axioms Pointers.pointer_bound
end Pointers
