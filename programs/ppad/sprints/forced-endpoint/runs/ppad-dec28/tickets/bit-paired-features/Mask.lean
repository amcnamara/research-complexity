import Mathlib.Data.Matrix.Rank
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Max

/- A transcript need not contain a large square. Its indicator can instead
   erase the off-transcript entries of an arbitrary leaf completion. -/
namespace Paired

open Finset
abbrev F := ZMod 2
abbrev Word (k : ℕ) := Fin k → F
variable {k : ℕ}

/-- Additive degree on the binary cube. -/
def Deg : ℕ → (Word k → F) → Prop
  | 0, f => ∀ x y, f x = f y
  | d+1, f => ∀ h, Deg d (fun x => f (x+h) - f x)

def alive (f : Word k → F) := univ.filter (fun x => f x ≠ 0)
def lit (z : Word k) := univ.filter (fun i => z i ≠ 0)

theorem weight (d : ℕ) (f : Word k → F) (hd : Deg d f) (a : Word k) (ha : f a ≠ 0) :
    2^k ≤ 2^d * (alive f).card := by
  have all (g : Word k → F) (n : ℕ) (full : ∀ x, g x ≠ 0) :
      2^k ≤ 2^n * (alive g).card := by
    have eq : alive g = univ := by ext x; simp [alive, full]
    rw [eq, card_univ]
    have he : Fintype.card (Word k) = 2^k := by simp [Word, F, Fintype.card_fun, ZMod.card]
    rw [he]
    exact Nat.le_mul_of_pos_left _ (by positivity)
  induction d generalizing f with
  | zero =>
    exact all f 0 (fun x => by rw [show f x = f a from hd x a]; exact ha)
  | succ d ih =>
    by_cases hc : ∀ x, f x = f a
    · exact all f _ (fun x => by rw [hc x]; exact ha)
    obtain ⟨b,hb⟩ := not_forall.mp hc
    let T := Equiv.addRight (b-a)
    let g := fun x => f (T x) - f x
    have hga : g a ≠ 0 := by simpa [g, T, sub_ne_zero] using hb
    have step := ih g (hd (b-a)) hga
    have sub : alive g ⊆ (alive f) ∪ (alive f).image T.symm := by
      intro x hx
      by_cases h : f x = 0
      · apply mem_union_right
        apply mem_image.mpr
        refine ⟨T x, ?_, T.symm_apply_apply x⟩
        simpa [alive, g, h] using hx
      · exact mem_union_left _ (by simp [alive, h])
    have bound : (alive g).card ≤ (alive f).card + (alive f).card :=
      (card_le_card sub).trans ((card_union_le _ _).trans
        (Nat.add_le_add_left card_image_le _))
    calc
      2^k ≤ 2^d * (alive g).card := step
      _ ≤ 2^d * ((alive f).card + (alive f).card) := Nat.mul_le_mul_left _ bound
      _ = _ := by rw [pow_succ, mul_assoc, two_mul]

def extend (z y : Word k) : Word k := fun i => if z i = 0 then y i else z i
def vary (z w y : Word k) : Word k := fun i => if z i = 0 then w i else w i + y i
abbrev Tab (k : ℕ) := Word k → Word k → Word k → F
def pull (P : Tab k) (z w y : Word k) := P (extend z y) (vary z w y) (vary z w y)

/-- Every surviving parameter changes only common data with an active mask. -/
theorem heaviest (P : Tab k) (h0 : P 0 0 0 ≠ 0) :
    ∃ z w, pull P z w 0 ≠ 0 ∧ ∀ y ∈ alive (pull P z w),
      P z (w+y) (w+y) ≠ 0 ∧ ∀ i, z i = 0 → y i = 0 := by
  let good := (univ : Finset (Word k × Word k)).filter (fun p => P p.1 p.2 p.2 ≠ 0)
  have nonempty : good.Nonempty := ⟨(0,0), by simp [good, h0]⟩
  obtain ⟨⟨z,w⟩, hg, best⟩ := good.exists_max_image (fun p => (lit p.1).card) nonempty
  refine ⟨z,w,?_,?_⟩
  · have e : extend z 0 = z := by funext i; simp [extend]; exact Eq.symm
    have v : vary z w 0 = w := by funext i; simp [vary]
    rw [pull, e, v]
    exact (mem_filter.mp hg).2
  intro y hy
  have valid : P (extend z y) (vary z w y) (vary z w y) ≠ 0 := (mem_filter.mp hy).2
  have sub : lit z ⊆ lit (extend z y) := by
    intro i hi
    have nz := (mem_filter.mp hi).2
    simp [lit, extend, nz]
  have eq := eq_of_subset_of_card_le sub (best (extend z y, vary z w y)
    (mem_filter.mpr ⟨mem_univ _, valid⟩))
  have clean (i : Fin k) (hi : z i = 0) : y i = 0 := by
    have out : i ∉ lit (extend z y) := by rw [← eq]; simp [lit, hi]
    simpa [lit, extend, hi] using out
  have e : extend z y = z := by
    funext i
    by_cases hz : z i = 0 <;> simp [extend, hz, clean]
  have v : vary z w y = w+y := by
    funext i
    by_cases hz : z i = 0 <;> simp [vary, hz, clean]
  rw [e, v] at valid
  exact ⟨valid, clean⟩

def Factors (M : Word k → Word k → F) (n : ℕ) : Prop :=
  ∃ (a : Word k → Fin n → F) (b : Fin n → Word k → F),
    ∀ x y, M x y = ∑ i, a x i * b i y

def agrees (z x y : Word k) : Prop := ∀ i, z i ≠ 0 → x i = y i

open scoped Classical in
/-- The mask matrix and leaf need factorization only for a single fixed mask.
    No restriction is placed on leaf values outside the selected transcript. -/
theorem leafBound (P R : Tab k) (d L D : ℕ)
    (h0 : P 0 0 0 ≠ 0) (deg : ∀ z w, Deg d (pull P z w))
    (leaf : ∀ z x y, P z x y * R z x y =
      if P z x y ≠ 0 ∧ agrees z x y then 1 else 0)
    (hP : ∀ z, Factors (P z) L) (hR : ∀ z, Factors (R z) D) :
    2 ^ k ≤ 2 ^ d * (L * D) := by
  obtain ⟨z,w,at0,h⟩ := heaviest P h0
  obtain ⟨a,b,hp⟩ := hP z
  obtain ⟨c,e,hr⟩ := hR z
  let S := alive (pull P z w)
  let X := ↥S
  let A : Matrix X (Fin L × Fin D) F :=
    Matrix.of (fun i j => a (w+i.val) j.1 * c (w+i.val) j.2)
  let B : Matrix (Fin L × Fin D) X F :=
    Matrix.of (fun j i => b j.1 (w+i.val) * e j.2 (w+i.val))
  have one : A * B = 1 := by
    ext i j
    have product : (A * B) i j = P z (w+i.val) (w+j.val) * R z (w+i.val) (w+j.val) := by
      rw [hp, hr, Finset.sum_mul_sum, Matrix.mul_apply, Fintype.sum_prod_type]
      apply Finset.sum_congr rfl
      intro l _
      apply Finset.sum_congr rfl
      intro p _
      exact mul_mul_mul_comm _ _ _ _
    rw [product, leaf, Matrix.one_apply]
    have iff_eq : P z (w+i.val) (w+j.val) ≠ 0 ∧ agrees z (w+i.val) (w+j.val) ↔ i = j := by
      constructor
      · rintro ⟨_,eq⟩
        apply Subtype.ext
        funext l
        by_cases hz : z l = 0
        · rw [(h i.val i.property).2 l hz, (h j.val j.property).2 l hz]
        · exact add_left_cancel (show w l + i.val l = w l + j.val l from eq l hz)
      · rintro rfl
        exact ⟨(h i.val i.property).1, fun _ _ => rfl⟩
    simp only [iff_eq]
  have card := (Matrix.rank_mul_le_left A B).trans A.rank_le_card_width
  rw [one, Matrix.rank_one] at card
  have cost : S.card ≤ L * D := by simpa [X] using card
  exact (weight d _ (deg z w) 0 at0).trans (Nat.mul_le_mul_left _ cost)

section Algebra

variable {a b d : ℕ} {f g : Word k → F}

theorem Deg.add (hf : Deg d f) (hg : Deg d g) : Deg d (fun x => f x + g x) := by
  induction d generalizing f g with
  | zero => exact fun x y => congrArg₂ (· + ·) (hf x y) (hg x y)
  | succ d ih =>
    intro h
    simpa only [add_sub_add_comm] using ih (hf h) (hg h)

theorem Deg.step (hf : Deg d f) : Deg (d+1) f := by
  induction d generalizing f with
  | zero =>
    intro h x y
    exact congrArg₂ (· - ·) (hf (x+h) (y+h)) (hf x y)
  | succ _ ih => exact fun h => ih (hf h)

theorem Deg.raise (hf : Deg a f) (le : a ≤ b) : Deg b f := by
  induction le with
  | refl => exact hf
  | step _ ih => exact ih.step

theorem Deg.shift (hf : Deg d f) (a : Word k) : Deg d (fun x => f (x+a)) := by
  induction d generalizing f with
  | zero => exact fun x y => hf (x+a) (y+a)
  | succ d ih =>
    intro h
    have eq : (fun x => f (x+h+a) - f (x+a)) = fun x => f (x+a+h) - f (x+a) := by
      funext x
      rw [add_right_comm x h a]
    rw [eq]
    exact ih (hf h)

theorem Deg.times (hf : Deg d f) (c : F) : Deg d (fun x => f x * c) := by
  induction d generalizing f with
  | zero => exact fun x y => congrArg (· * c) (hf x y)
  | succ d ih =>
    intro h
    simpa only [sub_mul] using ih (hf h)

theorem Deg.mul (hf : Deg a f) (hg : Deg b g) : Deg (a+b) (fun x => f x * g x) := by
  induction a generalizing b f g with
  | zero =>
    have h : f = fun _ => f 0 := funext (fun x => hf x 0)
    rw [h, Nat.zero_add]
    simpa only [mul_comm] using hg.times (f 0)
  | succ a ia =>
    induction b generalizing f g with
    | zero =>
      have h : g = fun _ => g 0 := funext (fun x => hg x 0)
      rw [h, Nat.add_zero]
      exact hf.times _
    | succ b ib =>
      intro h
      have l := ib (hf.shift h) (hg h)
      have r := ia (hf h) hg
      rw [Nat.succ_add] at l
      have he : (fun x => f (x+h) * g (x+h) - f x * g x) =
          fun x => f (x+h) * (g (x+h) - g x) + (f (x+h) - f x) * g x := by
        funext x
        rw [mul_sub, sub_mul, sub_add_sub_cancel]
      rw [he]
      exact (l.add r).raise (by change a+b+1 ≤ a+1+b; omega)

def mon (s : Finset (Fin k)) (x : Word k) : F := ∏ i ∈ s, x i

theorem mon_deg (s : Finset (Fin k)) (a : Word k → Word k)
    (ha : ∀ i, Deg 1 (fun x => a x i)) : Deg s.card (fun x => mon s (a x)) := by
  induction s using Finset.induction_on with
  | empty => simp [mon, Deg]
  | @insert i s hi ih =>
    have h := (ha i).mul ih
    rw [Nat.add_comm] at h
    simpa only [mon, card_insert_of_not_mem hi, prod_insert hi] using h

/-- Multilinear presentation in the mask, row and column variables. -/
inductive Poly (d : ℕ) : Tab k → Prop where
  | term (c : F) (s u v : Finset (Fin k)) (bound : s.card + u.card + v.card ≤ d) :
      Poly d (fun z x y => mon s z * mon u x * mon v y * c)
  | plus {P Q} (p : Poly d P) (q : Poly d Q) : Poly d (fun z x y => P z x y + Q z x y)

theorem pull_degree {P : Tab k} (h : Poly d P) (z w : Word k) :
    Deg d (pull P z w) := by
  have e (i : Fin k) : Deg 1 (fun x => extend z x i) := by
    intro a u v
    by_cases hz : z i = 0 <;> simp [extend, hz]
  have f' (i : Fin k) : Deg 1 (fun x => vary z w x i) := by
    intro a u v
    by_cases hz : z i = 0 <;> simp [vary, hz, ← add_assoc]
  induction h with
  | term c s u v bound =>
    exact ((((mon_deg s _ e).mul (mon_deg u _ f')).mul (mon_deg v _ f')).times c).raise bound
  | plus _ _ ip iq => exact ip.add iq

theorem mon_union (s t : Finset (Fin k)) (x : Word k) :
    mon s x * mon t x = mon (s ∪ t) x := by
  unfold mon
  rw [← prod_union_inter]
  by_cases h : ∀ i ∈ s ∩ t, x i = 1
  · rw [prod_eq_one h, mul_one]
  · push_neg at h
    obtain ⟨i,mem,ne⟩ := h
    have binary : ∀ a : F, a ≠ 1 → a = 0 := by decide
    have hi : i ∈ s ∪ t := mem_union_left _ (mem_inter.mp mem).1
    rw [prod_eq_zero hi (binary _ ne), zero_mul]

theorem Poly.mul {P Q : Tab k} (p : Poly a P) (q : Poly b Q) :
    Poly (a+b) (fun z x y => P z x y * Q z x y) := by
  induction p with
  | plus _ _ ip iq =>
    simp only [add_mul]
    exact .plus ip iq
  | term c s u v bd =>
    induction q with
    | plus _ _ ip iq =>
      simp only [mul_add]
      exact .plus ip iq
    | term c' s' u' v' bd' =>
      have bound : (s ∪ s').card + (u ∪ u').card + (v ∪ v').card ≤ a+b := by
        have := card_union_le s s'
        have := card_union_le u u'
        have := card_union_le v v'
        omega
      convert Poly.term (c*c') (s ∪ s') (u ∪ u') (v ∪ v') bound using 1
      funext z x y
      simp only [← mon_union]
      ac_rfl

theorem tests {I : Type} (s : Finset I) (P : I → Tab k) (h : ∀ i, Poly 2 (P i)) :
    Poly (2*s.card) (fun z x y => ∏ i ∈ s, P i z x y) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    simpa [mon] using (Poly.term (k := k) (d := 0) 1 ∅ ∅ ∅ (by simp))
  | @insert i s hi ih =>
    rw [card_insert_of_not_mem hi, Nat.mul_succ, Nat.add_comm]
    simp only [prod_insert hi]
    exact (h i).mul ih

#print axioms tests

end Algebra

section Split
abbrev Low (k t : ℕ) := {s : Finset (Fin k) // s.card ≤ t}
abbrev Strict (k t : ℕ) := {s : Finset (Fin k) // s.card < t}
abbrev Slots (k t : ℕ) := Low k t ⊕ Strict k t

/-- The low row monomials and the strictly lower column monomials suffice. -/
theorem group {P : Tab k} {t : ℕ} (p : Poly (2*t) P) (z : Word k) :
    ∃ (u : Low k t → Word k → F) (v : Word k → Strict k t → F),
      ∀ x y, P z x y =
        (∑ i : Low k t, mon i.val x * u i y) + ∑ j : Strict k t, v x j * mon j.val y := by
  induction p with
  | term c s l r bd =>
    by_cases hl : l.card ≤ t
    · let a : Low k t := ⟨l,hl⟩
      refine ⟨fun i y => if i = a then mon s z * mon r y * c else 0, fun _ _ => 0, ?_⟩
      intro x y
      simp [mul_ite, a]
      ac_rfl
    · have hr : r.card < t := by omega
      let b : Strict k t := ⟨r,hr⟩
      refine ⟨fun _ _ => 0, fun x j => if j = b then mon s z * mon l x * c else 0, ?_⟩
      intro x y
      simp [ite_mul, b]
      ac_rfl
  | plus _ _ ip iq =>
    obtain ⟨a,b,h⟩ := ip
    obtain ⟨c,e,g⟩ := iq
    refine ⟨fun i y => a i y + c i y, fun x j => b x j + e x j, ?_⟩
    intro x y
    simp only [h, g, mul_add, add_mul, sum_add_distrib]
    exact add_add_add_comm _ _ _ _

theorem splitCost {P : Tab k} {t : ℕ} (p : Poly (2*t) P) (z : Word k) :
    Factors (P z) (Fintype.card (Slots k t)) := by
  obtain ⟨u,v,h⟩ := group p z
  let E := Fintype.equivFin (Slots k t)
  let a := fun (x : Word k) (i : Slots k t) =>
    Sum.elim (fun l : Low k t => mon l.val x) (v x) i
  let b := fun (i : Slots k t) (y : Word k) =>
    Sum.elim (fun l => u l y) (fun r : Strict k t => mon r.val y) i
  refine ⟨fun x j => a x (E.symm j), fun j y => b (E.symm j) y, ?_⟩
  intro x y
  rw [← Equiv.sum_comp E]
  simp only [Equiv.symm_apply_apply, Fintype.sum_sum_type]
  exact h x y

open scoped Classical in
theorem pairedCost (P R : Tab k) (t D : ℕ)
    (h0 : P 0 0 0 ≠ 0) (poly : Poly (2*t) P)
    (leaf : ∀ z x y, P z x y * R z x y =
      if P z x y ≠ 0 ∧ agrees z x y then 1 else 0)
    (hR : ∀ z, Factors (R z) D) :
    2^k ≤ 2^(2*t) * (Fintype.card (Slots k t) * D) :=
  leafBound P R _ _ _ h0 (pull_degree poly) leaf (splitCost poly) hR

#print axioms pairedCost
end Split

#print axioms pull_degree

#print axioms leafBound
#print axioms weight
#print axioms heaviest
end Paired
