import Std

/- Independent weighted hitting check for the parameter range used in
   the scalar claim. A family may include repeated labels. The set of
   live witnesses records support, with weights counted separately. -/
namespace Shrink

variable {P : Type}

def sub (s t : P → Prop) : Prop := ∀ i, s i → t i
def join (s t : P → Prop) (i : P) : Prop := s i ∨ t i

/-- No single deletion leaves a set that, together with the mask, covers
    any live witness. This only needs to be tested at the width cap. -/
structure Stuck (live : (P → Prop) → Prop) (x a : P → Prop) : Prop where
  member : live a
  blocked : ∀ i, a i → ∀ b, live b →
    ¬ sub b (join x (fun j => a j ∧ j ≠ i))

variable {live : (P → Prop) → Prop} {x y a b : P → Prop}

theorem disjoint (h : Stuck live x a) (i : P) (hi : a i) : ¬ x i := by
  intro hx
  apply h.blocked i hi a h.member
  intro j hj
  by_cases e : j = i
  · exact Or.inl (e.symm ▸ hx)
  · exact Or.inr ⟨hj, e⟩

theorem forced (h : Stuck live x a) (hb : live b) (inside : sub b (join x a)) :
    sub a b := by
  intro i hi
  apply Classical.byContradiction
  intro absent
  apply h.blocked i hi b hb
  intro j hj
  rcases inside j hj with hx | ha
  · exact Or.inl hx
  · exact Or.inr ⟨ha, fun e => absent (e ▸ hj)⟩

/-- A union identifies the two sets, though multiple labels may still
    name the same witness. -/
theorem identify (h : Stuck live x a) (g : Stuck live y b)
    (eq : join x a = join y b) : a = b ∧ x = y := by
  have ab := forced h g.member (by rw [eq]; exact fun _ hj => Or.inr hj)
  have ba := forced g h.member (by rw [← eq]; exact fun _ hj => Or.inr hj)
  have e : a = b := funext fun i => propext ⟨ab i, ba i⟩
  subst b
  refine ⟨rfl, funext fun i => propext ⟨?_, ?_⟩⟩
  · intro hx
    have hy : join y a i := by rw [← eq]; exact Or.inl hx
    exact hy.resolve_right fun ha => disjoint h i ha hx
  · intro hy
    have hx : join x a i := by rw [eq]; exact Or.inl hy
    exact hx.resolve_right fun ha => disjoint g i ha hy

/-- At a fixed union, m and m' are the product weights of the recovered
    mask and its union. The deletion cost is summed over labels of that
    witness, of total weight v. N normalizes the original weights. -/
theorem oneUnion (m m' v N A B R w : Nat) (pos : 0 < B)
    (ratio : A^w * m ≤ B^w * m') (spread : R^w * v ≤ N)
    (rate : 512*B ≤ A*R) : 512^w * (m*v) ≤ m'*N := by
  apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos pos (n := w))
  calc
    _ = (512*B)^w * (m*v) := by rw [Nat.mul_pow]; ac_rfl
    _ ≤ (A*R)^w * (m*v) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left rate w)
    _ = (A^w*m)*(R^w*v) := by rw [Nat.mul_pow]; ac_rfl
    _ ≤ (B^w*m')*N := Nat.mul_le_mul ratio spread
    _ = _ := by ac_rfl

/- Each mask outcome is repeated according to its rational weight, so
   every live node has n equally weighted children. Depth t, width w,
   z leaves that fail to reach width zero. The entire state below a
   child can depend on that mask and the whole preceding history. -/
inductive Trials (n : Nat) : Nat → Nat → Nat → Prop
  | zero (t) : Trials n 0 t 0
  | stop (w) : Trials n (w+1) 0 1
  | step {w t} (stay drop : List Nat)
      (size : stay.length + drop.length = n)
      (rare : 128*stay.length ≤ n)
      (same : ∀ z ∈ stay, Trials n (w+1) t z)
      (smaller : ∀ z ∈ drop, Trials n w t z) :
      Trials n (w+1) (t+1) (stay.sum + drop.sum)

private theorem addBound {s c : Nat} (xs : List Nat) (h : ∀ z ∈ xs, s*z ≤ c) :
    s*xs.sum ≤ xs.length*c := by
  induction xs with
  | nil => simp
  | cons z xs ih =>
    have a := h z (by simp)
    have b := ih (fun i hi => h i (by simp [hi]))
    rw [List.sum_cons, List.length_cons, Nat.mul_add, Nat.succ_mul xs.length]
    omega

theorem potential {n w t z : Nat} (tree : Trials n w t z) :
    32^t * z ≤ n^t * 64^w := by
  induction tree with
  | zero => simp
  | stop => simp; exact Nat.pow_pos (by decide)
  | @step w t stay drop size rare _ _ ihs ihd =>
    have h := Nat.add_le_add (addBound stay ihs) (addBound drop ihd)
    rw [← Nat.mul_add, Nat.pow_succ 64] at h
    have cost : 32 * (stay.length * 64 + drop.length) ≤ n*64 := by omega
    calc
      _ = 32 * (32^t * (stay.sum + drop.sum)) := by rw [Nat.pow_succ]; ac_rfl
      _ ≤ _ := Nat.mul_le_mul_left 32 h
      _ = 32 * (stay.length * 64 + drop.length) * (n^t * 64^w) := by
        rw [Nat.mul_add, Nat.mul_add 32, Nat.add_mul]
        congr 1 <;> ac_rfl
      _ ≤ _ := Nat.mul_le_mul_right _ cost
      _ = _ := by rw [Nat.pow_succ n, Nat.pow_succ 64]; ac_rfl

theorem fourRounds {n d z : Nat} (tree : Trials n (2*d) (4*d) z) :
    2^(8*d) * z ≤ n^(4*d) := by
  have balance : 32^(4*d) = 64^(2*d)*2^(8*d) := by
    rw [Nat.pow_mul 32, Nat.pow_mul 64, Nat.pow_mul 2, ← Nat.mul_pow]
  have h := potential tree
  rw [balance, Nat.mul_assoc, Nat.mul_comm (n^(4*d))] at h
  exact Nat.le_of_mul_le_mul_left h (Nat.pow_pos (by decide))

#print axioms identify
#print axioms oneUnion
#print axioms fourRounds
end Shrink
