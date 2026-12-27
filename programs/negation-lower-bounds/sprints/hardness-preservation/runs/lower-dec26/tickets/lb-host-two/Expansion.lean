import Std

namespace Two.Expansion

variable {A I : Type}

/-- The finite union bound in the conditional law of one label. -/
theorem misses (xs : List A) (fs : List I) (p : A → I → Bool) (b : Nat)
    (few : ∀ i ∈ fs, (xs.filter (fun x => !(p x i))).length ≤ b) :
    xs.length ≤ (xs.filter (fun x => fs.all (p x))).length + fs.length * b := by
  induction fs with
  | nil =>
    have all : xs.filter (fun _ => true) = xs := by
      clear few
      induction xs <;> simp_all
    simp [all]
  | cons i t ih =>
    have h := ih (fun j hj => few j (by simp [hj]))
    have f := few i (by simp)
    have step : (xs.filter (fun x => t.all (p x))).length ≤
        (xs.filter (fun x => (i::t).all (p x))).length +
          (xs.filter (fun x => !(p x i))).length := by
      clear h ih few f
      induction xs with
      | nil => simp
      | cons x tail ht =>
        cases hp : p x i <;> cases hq : t.all (p x) <;>
          simp [List.filter_cons,hp,hq] at ht ⊢ <;> omega
    rw [List.length_cons, Nat.succ_mul t.length]
    omega

theorem half (xs : List A) (fs : List I) (p : A → I → Bool) (m : Nat)
    (size : fs.length ≤ m)
    (few : ∀ i ∈ fs, (xs.filter (fun x => !(p x i))).length ≤ xs.length / (2*m)) :
    xs.length ≤ 2 * (xs.filter (fun x => fs.all (p x))).length := by
  have h := misses xs fs p _ few
  have step := Nat.mul_le_mul_right (xs.length / (2*m)) size
  have h' := Nat.mul_div_le xs.length (2*m)
  rw [Nat.mul_assoc] at h'
  omega

/-- Prefix of the chosen order is paid for in the exposed set.
    Only heads later in that order can contribute new positions. -/
theorem forward (rel : I → I → Prop) (src pre extra : I → Prop)
    (later : ∀ i j, src i → rel i j → ¬ pre j → extra j)
    (cut : ∃ i j, src i ∧ rel i j ∧ ¬ src j ∧
      ¬ ((pre j ∧ ¬ src j) ∨ (extra j ∧ ¬ src j))) : False := by
  obtain ⟨i,j,hi,hij,hj,out⟩ := cut
  have npre : ¬ pre j := fun h => out (.inl ⟨h,hj⟩)
  exact out (.inr ⟨later i j hi hij npre,hj⟩)

#print axioms misses
#print axioms half
#print axioms forward
end Two.Expansion
