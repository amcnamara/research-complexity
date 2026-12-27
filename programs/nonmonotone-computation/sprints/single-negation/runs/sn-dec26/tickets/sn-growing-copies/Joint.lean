import Cross
open TotalCode
namespace GrowingGroups
variable {I J : Type}

/-- The gain of a fixed still-free candidate is decreasing in the prefix. -/
theorem residual (l : List I) (x r s : Word I) (below : sub r s) :
    size l (fun i => x i ∧ ¬s i) ≤ size l (fun i => x i ∧ ¬r i) := by
  exact subSize l fun i p => ⟨p.1,fun b => p.2 (below i b)⟩

theorem lastGain (ds : List Nat) (k : Nat) (all : ∀ e ∈ ds, k ≤ e) :
    ds.length * k ≤ ds.sum := by
  induction ds with
  | nil => simp
  | cons d ds ih =>
    have a : k ≤ d := all d (by simp)
    have b := ih (fun e m => all e (List.mem_cons_of_mem _ m))
    simp only [List.length_cons, List.sum_cons, Nat.succ_mul]
    omega

theorem singleCap (d r z q k : Nat) (nonzero : 0 < z)
    (charged : z*k ≤ d) (third : r ≤ 3*z) (scale : d ≤ r*q) :
    k ≤ 3*q := by
  apply Nat.le_of_mul_le_mul_left _ nonzero
  calc
    z * k ≤ r * q := Nat.le_trans charged scale
    _ ≤ 3 * z * q := Nat.mul_le_mul_right _ third
    _ = z * (3*q) := by ac_rfl

theorem repeats (u r q count : Nat) (half : r ≤ u+u)
    (ceiling : (count-1)*u ≤ q) :
    count*r ≤ r+2*q := by
  cases count with
  | zero => simp
  | succ c =>
    rw [Nat.succ_mul]
    have := Nat.mul_le_mul_left c half
    rw [Nat.mul_add] at this
    simp only [Nat.add_sub_cancel] at ceiling
    omega

theorem totalSlots (d r q count bits : Nat) (pos : 0 < r)
    (batches : count*r ≤ r+2*q) (scale : d ≤ r*q) (small : d ≤ q*q)
    (width : bits ≤ q*q) : count * (d*bits) ≤ 3*q^4 := by
  have cost : count*d ≤ 3*(q*q) := by
    apply Nat.le_of_mul_le_mul_left _ pos
    calc
      r*(count*d) = count*r*d := by ac_rfl
      _ ≤ (r+2*q)*d := Nat.mul_le_mul_right _ batches
      _ = r*d + 2*q*d := Nat.add_mul _ _ _
      _ ≤ r*(q*q) + 2*q*(r*q) :=
        Nat.add_le_add (Nat.mul_le_mul_left _ small) (Nat.mul_le_mul_left _ scale)
      _ = r*(3*(q*q)) := by
        have e : 2*q*(r*q) = 2*(r*(q*q)) := by ac_rfl
        rw [e,show r*(3*(q*q)) = 3*(r*(q*q)) by ac_rfl]
        omega
  rw [← Nat.mul_assoc]
  have z := Nat.mul_le_mul cost width
  rw [show 3*q^4 = 3*(q*q)*(q*q) by
    simp only [Nat.pow_succ,Nat.pow_zero,Nat.one_mul]
    ac_rfl]
  exact z

def image (r : Word I) (blocks : J → Word I) : Word I :=
  fun i => r i ∨ ∃ j, blocks j i ∧ ¬r i

theorem sandwich (r actual : Word I) (blocks : J → Word I)
    (lower : sub r actual) (each : ∀ j, sub (blocks j) actual) :
    (∀ j, sub (blocks j) (image r blocks)) ∧ sub (image r blocks) actual := by
  constructor
  · intro j i bit
    by_cases h : r i
    · exact Or.inl h
    exact Or.inr ⟨j,bit,h⟩
  · intro i bit
    rcases bit with h | ⟨j,on,_⟩
    · exact lower i h
    exact each j i on

theorem separated (before : I → I → Prop) (one zero : I → Prop)
    (ordered : ∀ x y, before x y → one x → zero y → False)
    (x y : J → I) (below : ∀ j, before (x j) (y j))
    (hits : ∃ j, one (x j)) (none : ∀ j, zero (y j)) : False := by
  obtain ⟨j,h⟩ := hits
  exact ordered _ _ (below j) h (none j)

theorem scaling (a q g r d : Nat) (copies : r = a*q) (gap : d+2*r = r*r)
    (width : 8*g = a*a*q*q) (enough : 2*r ≤ g) :
    7*g ≤ d ∧ d ≤ 8*g ∧ g ≤ d+1-g-g := by
  have h : 8*g = r*r := by rw [width,copies]; ac_rfl
  omega

theorem capacity (g v d : Nat) (positive : 0 < g) (big : v ≤ g)
    (plenty : 7*g ≤ d) : 12*g*2^v ≤ 2^d := by
  have h : g ≤ 2^g := Nat.le_of_lt Nat.lt_two_pow_self
  have m := Nat.pow_le_pow_right (n := 2) (by decide) big
  calc
    12*g*2^v ≤ 2^4*2^g*2^g :=
      Nat.mul_le_mul (Nat.mul_le_mul (by decide) h) m
    _ = 2^(4+g+g) := by rw [Nat.pow_add, Nat.pow_add]
    _ ≤ 2^d := Nat.pow_le_pow_right (by decide) (by omega)

#print axioms residual
#print axioms lastGain
#print axioms singleCap
#print axioms repeats
#print axioms totalSlots
#print axioms sandwich
#print axioms separated
#print axioms scaling
#print axioms capacity
end GrowingGroups
