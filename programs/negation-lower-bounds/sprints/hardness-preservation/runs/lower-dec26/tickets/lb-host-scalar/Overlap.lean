import Std

/-!
Extra factors in a product of stopped likelihoods on a single path,
then a weighted tree bound after clearing denominators.
-/
namespace Scalar.Overlap

variable {ι : Type}
structure Row (ι : Type) where
  active : ι → Bool
  support : ι → Bool
  sub : ∀ i, active i → support i

def hits (rs : List (Row ι)) (i : ι) : Nat :=
  (rs.filter (fun r => r.active i)).length

def repeated (p : List ι) (rs : List (Row ι)) : Nat :=
  (p.map (fun i => hits rs i - 1)).sum

def overlap (all : List ι) (r : Row ι) (rs : List (Row ι)) : Nat :=
  (all.filter (fun i => r.support i && rs.any (fun s => s.support i))).length

/-- The tail is earlier in the tuple order. -/
def budget (all : List ι) (B : Nat) : List (Row ι) → Nat
  | [] => 0
  | r::rs => min B (overlap all r rs) + budget all B rs

theorem shared (rs : List (Row ι)) (i : ι) (e : hits rs i ≠ 0) :
    rs.any (fun r => r.support i) = true := by
  simp [hits] at e
  obtain ⟨s,h,hs⟩ := e
  exact List.any_eq_true.mpr ⟨s,h,s.sub i hs⟩

theorem split (p : List ι) (r : Row ι) (rs : List (Row ι)) :
    repeated p (r::rs) =
      (p.filter (fun i => r.active i && decide (hits rs i ≠ 0))).length +
      repeated p rs := by
  induction p with
  | nil => simp [repeated]
  | cons i p ih =>
    unfold repeated at *
    rw [List.map_cons, List.sum_cons, ih, List.filter_cons,
        List.map_cons, List.sum_cons]
    have e : hits (r::rs) i = hits rs i + (if r.active i then 1 else 0) := by
      cases h : r.active i <;> simp [hits, List.filter_cons, h]
    rw [e]
    by_cases z : hits rs i = 0 <;> cases h : r.active i <;> simp [z,h] <;> omega

theorem filt {f g : ι → Bool} (p : List ι) (step : ∀ i, f i → g i) :
    (p.filter f).length ≤ (p.filter g).length := by
  induction p with
  | nil => simp
  | cons i p ih =>
    cases h : f i
    · cases t : g i <;> simp [List.filter_cons,h,t] <;> omega
    · simp [List.filter_cons,h,step i h,ih]

theorem extra_bound (all p : List ι) (sub : p.Sublist all)
    (B : Nat) (rs : List (Row ι))
    (capped : ∀ r ∈ rs, (p.filter r.active).length ≤ B) :
    repeated p rs ≤ budget all B rs := by
  induction rs with
  | nil =>
    clear capped sub
    induction p with
    | nil => simp [repeated, budget]
    | cons _ _ ih => simp [repeated, hits, budget] at *; exact ih
  | cons r rs ih =>
    rw [split, budget]
    refine Nat.add_le_add (Nat.le_min.mpr ⟨?_,?_⟩) (ih (fun s hs => capped s (by simp [hs])))
    · exact Nat.le_trans (filt p (fun _ h => (Bool.and_eq_true _ _ |>.mp h).1))
        (capped r (by simp))
    · unfold overlap
      refine Nat.le_trans ?_ (sub.filter _).length_le
      apply filt
      intro i hi
      simp only [Bool.and_eq_true, decide_eq_true_eq] at *
      exact ⟨r.sub i hi.1, shared rs i hi.2⟩

/-- Entry C R x y bounds a weighted subtree with value x/y.
At a free probe the two weights are a/(a+b) and b/(a+b).
At a forced probe with n+1 active copies only the high branch survives,
with n factors (a+b)/a left over after paying for its probability.
A path excluded by the event being tested contributes zero. -/
inductive Entry (C : Nat) : Nat → Nat → Nat → Prop where
  | fail (R : Nat) : Entry C R 0 1
  | stop (R : Nat) : Entry C R 1 1
  | fork {R x y u v a b : Nat} : 0 < a → 0 < b →
      Entry C R x y → Entry C R u v →
      Entry C R (a*x*v + b*u*y) ((a+b)*y*v)
  | force {R x y a b n : Nat} : 0 < a → 0 < b → a+b ≤ C*a →
      Entry C R x y → Entry C (R+n) ((a+b)^n*x) (a^n*y)

theorem expectation {C R x y : Nat} (hc : 1 ≤ C) (e : Entry C R x y) :
    x ≤ C^R*y := by
  induction e with
  | fail => exact Nat.zero_le _
  | stop R =>
    have h := Nat.pow_le_pow_left hc R
    simpa using h
  | @fork R x y u v a b _ _ _ _ h g =>
    calc
      _ ≤ a*(C^R*y)*v + b*(C^R*v)*y :=
        Nat.add_le_add (Nat.mul_le_mul_right v (Nat.mul_le_mul_left a h))
          (Nat.mul_le_mul_right y (Nat.mul_le_mul_left b g))
      _ = _ := by rw [Nat.add_mul a b, Nat.add_mul, Nat.mul_add]; congr 1 <;> ac_rfl
  | @force R x y a b n _ _ bound _ h =>
    calc
      _ ≤ (C*a)^n*(C^R*y) := Nat.mul_le_mul (Nat.pow_le_pow_left bound _) h
      _ = _ := by rw [Nat.mul_pow, Nat.pow_add]; ac_rfl

#print axioms extra_bound
#print axioms expectation
end Scalar.Overlap
