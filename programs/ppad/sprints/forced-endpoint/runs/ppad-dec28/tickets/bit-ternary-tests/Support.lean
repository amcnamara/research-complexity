import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Push

/- Boolean support over the ternary field. A toggle difference in characteristic
   three need not drop degree, so orient the two restrictions consistently. -/
namespace TernarySupport
open Finset Function
abbrev F := ZMod 3
abbrev X (n : ℕ) := Fin n → Bool
variable {n d e : ℕ} {f g : X n → F}

def mon (s : Finset (Fin n)) (x : X n) : F :=
  ∏ i ∈ s, if x i then 1 else 0

inductive Poly (d : ℕ) : (X n → F) → Prop where
  | term (c : F) (s : Finset (Fin n)) (bound : s.card ≤ d) :
      Poly d (fun x => mon s x * c)
  | plus {p q} (hp : Poly d p) (hq : Poly d q) : Poly d (fun x => p x + q x)

theorem const (a : F) : Poly d (fun _ : X n => a) := by
  simpa [mon] using (Poly.term (n := n) (d := d) a ∅ (by simp))

theorem mon_union (s r : Finset (Fin n)) (x : X n) :
    mon s x * mon r x = mon (s ∪ r) x := by
  unfold mon
  rw [← prod_union_inter]
  by_cases h : ∀ i ∈ s ∩ r, x i = true
  · rw [prod_eq_one (s := s ∩ r) (by intro i hi; simp [h i hi]), mul_one]
  · push_neg at h
    obtain ⟨i,mem,ne⟩ := h
    have hi : i ∈ s ∪ r := mem_union_left _ (mem_inter.mp mem).1
    rw [prod_eq_zero hi (by simp [ne]), zero_mul]

theorem Poly.mul (p : Poly d f) (q : Poly e g) : Poly (d+e) (fun x => f x * g x) := by
  induction p with
  | plus _ _ ip iq =>
    simp only [add_mul]
    exact .plus ip iq
  | term c s hs =>
    induction q with
    | plus _ _ ip iq =>
      simp only [mul_add]
      exact .plus ip iq
    | term a r hr =>
      convert Poly.term (c*a) (s ∪ r) ((card_union_le s r).trans (Nat.add_le_add hs hr)) using 1
      funext x
      rw [← mon_union, mul_mul_mul_comm]

def deriv (i : Fin n) (f : X n → F) (x : X n) :=
  f (update x i true) - f (update x i false)

theorem stable {i : Fin n} {s : Finset (Fin n)} (hi : i ∉ s) (x : X n) (b : Bool) :
    mon s (update x i b) = mon s x := by
  apply prod_congr rfl
  intro j hj
  have h : j ≠ i := ne_of_mem_of_not_mem hj hi
  simp [update_of_ne h]

theorem drop (p : Poly (d+1) f) (i : Fin n) : Poly d (deriv i f) := by
  induction p with
  | plus _ _ ip iq =>
    unfold deriv
    simpa only [deriv, add_sub_add_comm] using ip.plus iq
  | term c s bd =>
    by_cases hi : i ∈ s
    · have size : (s.erase i).card ≤ d := by rw [card_erase_of_mem hi]; omega
      convert Poly.term c (s.erase i) size using 1
      funext x
      have piece (b : Bool) :
          mon s (update x i b) = (if b then 1 else 0) * mon (s.erase i) x := by
        rw [← stable (i := i) (show i ∉ s.erase i by simp) x b]
        unfold mon
        rw [← mul_prod_erase _ _ hi, update_self]
      simp [deriv, piece]
    · unfold deriv
      simpa [stable hi] using (const (n := n) (d := d) 0)

def alive (f : X n → F) := univ.filter fun x => f x ≠ 0

theorem nonflat (a b : X n) (hab : f a ≠ f b) :
    ∃ i x, deriv i f x ≠ 0 := by
  by_contra! all
  have one (i : Fin n) (x : X n) (c : Bool) : f (update x i c) = f x := by
    have eq := sub_eq_zero.mp (all i x)
    calc
      _ = f (update x i (x i)) := by cases c <;> cases h : x i <;> simp [eq]
      _ = _ := by simp
  let mix := fun (s : Finset (Fin n)) (i : Fin n) => if i ∈ s then b i else a i
  have fixed (s) : f (mix s) = f a := by
    induction s using Finset.induction_on with
    | empty => simp [mix]
    | @insert i s _ ih =>
      have eq : mix (insert i s) = update (mix s) i (b i) := by
        funext j
        by_cases hj : j = i
        · subst j; simp [mix]
        · simp [mix, hj, update_of_ne hj]
      rw [eq, one, ih]
  exact hab (by simpa [mix] using (fixed univ).symm)

theorem weight (d : ℕ) (p : Poly d f) (a : X n) (ha : f a ≠ 0) :
    2^n ≤ 2^d * (alive f).card := by
  induction d generalizing f a with
  | zero =>
    have hc (x y : X n) : f x = f y := by
      clear ha
      induction p with
      | term c s h =>
        have hs : s = ∅ := card_eq_zero.mp (by omega)
        simp [hs, mon]
      | plus _ _ ih jh => exact congrArg₂ (· + ·) ih jh
    have full : alive f = univ := by ext x; simp [alive, hc x a, ha]
    simp [full, X, Fintype.card_fun]
  | succ d ih =>
    by_cases full : ∀ b, f b ≠ 0
    · have eq : alive f = univ := by ext x; simp [alive, full]
      rw [eq, card_univ, show Fintype.card (X n) = 2^n by simp [X, Fintype.card_fun]]
      exact Nat.le_mul_of_pos_left _ (by positivity)
    push_neg at full
    obtain ⟨b,hb⟩ := full
    obtain ⟨i,x,hx⟩ := nonflat (f := f) a b (by rwa [hb])
    let flip := fun (w : X n) => update w i (!(w i))
    have sub : alive (deriv i f) ⊆ alive f ∪ (alive f).image flip := by
      intro w hw
      have nz := (mem_filter.mp hw).2
      by_cases out : f w = 0
      · apply mem_union_right
        refine mem_image.mpr ⟨flip w, mem_filter.mpr ⟨mem_univ _,?_⟩, by simp [flip]⟩
        have own : f (update w i (w i)) = 0 := by simpa using out
        cases h : w i <;> simp [deriv, flip, h] at own nz ⊢ <;> simpa [own] using nz
      · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _,out⟩)
    have bound := (card_le_card sub).trans ((card_union_le _ _).trans
      (Nat.add_le_add_left card_image_le _))
    exact (ih (drop p i) x hx).trans (by
      rw [pow_succ, mul_assoc, two_mul]
      exact Nat.mul_le_mul_left _ bound)

#print axioms weight
section Joint
variable {ι : Type} (s : Finset ι) (test : ι → X n → F) (degree : ι → ℕ)

def pass (x : X n) := ∏ i ∈ s, (1 + (test i x * test i x) * (-1))

theorem pass_deg (h : ∀ i, Poly (degree i) (test i)) :
    Poly (2 * ∑ i ∈ s, degree i) (pass s test) := by
  classical
  unfold pass
  induction s using Finset.induction_on with
  | empty => simpa using (const (n := n) (d := 0) 1)
  | @insert i s hi ih =>
    have factor := ((h i).mul (h i)).mul (const (d := 0) (-1))
    rw [add_zero] at factor
    simp only [prod_insert hi, sum_insert hi, mul_add, two_mul]
    rw [← two_mul (∑ j ∈ s, degree j)]
    exact ((const 1).plus factor).mul ih

theorem pass_iff (x : X n) : pass s test x ≠ 0 ↔ ∀ i ∈ s, test i x = 0 := by
  have single : ∀ a : F, 1+a*a*(-1) ≠ 0 ↔ a = 0 := by decide
  simp only [pass, prod_ne_zero_iff, single]

theorem candidates (h : ∀ i, Poly (degree i) (test i))
    (a : X n) (ha : ∀ i ∈ s, test i a = 0) :
    2^n ≤ 2^(2 * ∑ i ∈ s, degree i) *
      (univ.filter (fun x => ∀ i ∈ s, test i x = 0)).card := by
  have hw := weight _ (pass_deg s test degree h) a ((pass_iff s test a).mpr ha)
  simpa only [alive, pass_iff] using hw

#print axioms candidates
end Joint

end TernarySupport
