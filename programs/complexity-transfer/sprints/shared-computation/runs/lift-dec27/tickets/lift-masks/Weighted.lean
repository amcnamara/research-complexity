import Cubes

/-! An upper bound on s^codimension for every subcube in the image
bounds the weighted measure of the whole rectangle. -/
namespace Masks
open scoped Classical
variable {q M : ℚ} {n : ℕ}

def Cap (q : ℚ) (A : Set (Row n)) (B : Set (Col n)) (M : ℚ) :=
  ∀ C, Contains A B C → s q ^ pins C ≤ M

lemma base {A : Set (Row 0)} {B : Set (Col 0)} (hm : 0 ≤ M)
    (h : Cap q A B M) : mass fair A * mass (tilted q) B ≤ M := by
  let r : Row 0 := Fin.elim0
  let c : Col 0 := Fin.elim0
  have eq (X : Type) [Fintype X] (w : X → ℚ) (E : Set (Word X 0)) (u : Word X 0) :
      mass w E = if u ∈ E then 1 else 0 := by
    unfold mass
    rw [Fintype.sum_subsingleton _ u]
    simp
  rw [eq _ fair A r, eq _ (tilted q) B c]
  by_cases hr : r ∈ A
  · by_cases hc : c ∈ B
    · have b := h (fun _ => none) (fun z _ => ⟨r,hr,c,hc,Subsingleton.elim _ z⟩)
      simpa [hr,hc,pins] using b
    · simpa [hc] using hm
  · simpa [hr] using hm

theorem weighted (lo : 0 < q) (hi : q < 1) (A : Set (Row n)) (B : Set (Col n))
    (hm : 0 ≤ M) (cap : Cap q A B M) :
    mass fair A * mass (tilted q) B ≤ M := by
  induction n generalizing M with
  | zero => exact base hm cap
  | succ n ih =>
    have sp := sPos lo hi
    have nz := tilted0 lo hi
    have fixed {X : Set (Row n)} {Y : Set (Col n)} {b : Bool}
        (e : Extends A B X Y (some b)) : s q * mass fair X * mass (tilted q) Y ≤ M := by
      have sub : Cap q X Y (M / s q) := by
        intro C h
        apply (le_div_iff₀ sp).mpr
        simpa only [pinPre,Option.isSome_some,if_true,add_comm 1,pow_succ] using
          cap _ (extendFace e h)
      rw [mul_assoc,mul_comm]
      exact (le_div_iff₀ sp).mp (ih X Y (div_nonneg hm sp.le) sub)
    have free {X : Set (Row n)} {Y : Set (Col n)}
        (e : Extends A B X Y none) : mass fair X * mass (tilted q) Y ≤ M := by
      apply ih X Y hm
      intro C h
      simpa [pinPre] using cap _ (extendFace e h)
    let U := sec A false ∪ sec A true
    let I := sec A false ∩ sec A true
    let V := sec B (false,false) ∪ sec B (false,true)
    let J := sec B (false,false) ∩ sec B (false,true)
    have ua : mass fair A ≤ mass fair U := by
      obtain ⟨u,h⟩ := avgPick (fun i => mass fair (sec A i))
      rw [rows]
      apply h.trans
      apply mono fair0
      cases u
      · exact Set.subset_union_left
      · exact Set.subset_union_right
    have ry : mass fair U + mass fair I = 2 * mass fair A := by
      rw [rows,unionInter]
      unfold avg
      ring
    have cy : mass (tilted q) V + mass (tilted q) J = 2 * slice q B false := by
      rw [unionInter]
      unfold slice avg
      ring
    have ma := mass0 fair0 A
    have nn (c : Bool) : 0 ≤ slice q B c := avg0 fun _ => mass0 nz _
    have cc : s q * mass fair U * slice q B true ≤ M := by
      obtain ⟨v,h⟩ := avgPick (fun i => mass (tilted q) (sec B (true,i)))
      exact (mul_le_mul_of_nonneg_left h (mul_nonneg sp.le (mass0 fair0 U))).trans
        (fixed (fixC A B v))
    have mm : s q * mass fair A * slice q B false ≤ M := by
      obtain ⟨u,h⟩ := avgPick (fun i => mass fair (sec A i))
      obtain ⟨v,g⟩ := avgPick (fun i => mass (tilted q) (sec B (false,i)))
      rw [rows]
      exact (mul_le_mul (mul_le_mul_of_nonneg_left h sp.le) g (nn false)
        (mul_nonneg sp.le (mass0 fair0 _))).trans (fixed (fixM A B u v))
    rw [cols]
    exact combine lo hi ma ua (mass0 fair0 I) (nn false) hm ry cy cc mm
      (free (freeB A B)) (free (freeA A B))

theorem forbidden (lo : 0 < q) (hi : q < 1) {k : ℕ}
    {A : Set (Row n)} {B : Set (Col n)} (h : ∀ C, Contains A B C → k ≤ pins C) :
    mass fair A * mass (tilted q) B ≤ s q ^ k :=
  weighted lo hi A B (pow_nonneg (sPos lo hi).le _)
    (fun C g => pow_le_pow_of_le_one (sPos lo hi).le (sLe q) (h C g))

#print axioms forbidden
end Masks
