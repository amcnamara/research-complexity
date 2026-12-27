import Std

namespace MeetLaws

variable {I : Type} (xs : List I) (x y z : I → Bool)

def wt (u : I → Bool) := (xs.filter u).length
def dist (u v : I → Bool) := wt xs (fun i => u i != v i)

theorem meetId : dist xs x y + 2 * wt xs (fun i => x i && y i) =
    wt xs x + wt xs y := by
  unfold dist wt
  induction xs with
  | nil => simp
  | cons i tl ih =>
    cases hx : x i <;> cases hy : y i <;>
      simp [List.filter_cons,hx,hy] <;> omega

theorem joinId : dist xs x y + wt xs x + wt xs y =
    2 * wt xs (fun i => x i || y i) := by
  unfold dist wt
  induction xs with
  | nil => simp
  | cons i tl ih =>
    cases hx : x i <;> cases hy : y i <;> simp [List.filter_cons,hx,hy] <;> omega

theorem triangle : dist xs x z ≤ dist xs x y + dist xs y z := by
  unfold dist wt
  induction xs with
  | nil => simp
  | cons i tl ih =>
    cases hx : x i <;> cases hy : y i <;> cases hz : z i <;>
      simp [List.filter_cons,hx,hy,hz] <;> omega

variable {xs x y z} {b p : Nat}

/-- The two endpoints may be arbitrary rejects, including nonmaximal ones. -/
theorem meetRadius (hx : wt xs x ≤ b) (hy : wt xs y ≤ b)
    (hm : p ≤ wt xs (fun i => x i && y i)) :
    dist xs x y ≤ 2 * (b-p) := by
  have := meetId xs x y
  omega

/-- A surviving conflict path confines the two endpoints to one ball. -/
theorem pathRadius (hx : p ≤ wt xs x) (hy : p ≤ wt xs y) (hz : p ≤ wt xs z)
    (hxy : wt xs (fun i => x i || y i) ≤ b)
    (hyz : wt xs (fun i => y i || z i) ≤ b) :
    dist xs x z ≤ 4 * (b-p) := by
  have e := joinId xs x y
  have f := joinId xs y z
  have t := triangle xs x y z
  omega

/-- Child counts after zeroing each live bit once. At or below the top,
    a false word has no successful deletion of a one. -/
theorem extendTop {j r v c : Nat} {yes : Prop}
    (hjr : j ≤ r) (hv : v ≤ r)
    (good : v < j → yes → r-v ≤ c)
    (bad : v < j → ¬ yes → c = 0)
    (edge : v = j → ¬ yes → c ≤ r-j) :
    (j < v ∨ (v = j ∧ yes) ∨ r-j+1 ≤ c) ↔ j < v ∨ yes := by
  constructor
  · rintro (gt | ⟨_,h⟩ | cnt)
    · exact .inl gt
    · exact .inr h
    · by_cases h : yes
      · exact .inr h
      left
      by_cases lt : v < j
      · have := bad lt h
        omega
      by_cases eq : v = j
      · have := edge eq h
        omega
      omega
  · rintro (gt | h)
    · exact .inl gt
    by_cases lt : v < j
    · have := good lt h
      exact .inr (.inr (by omega))
    by_cases eq : v = j
    · exact .inr (.inl ⟨eq,h⟩)
    exact .inl (by omega)

#print axioms meetRadius
#print axioms pathRadius
#print axioms extendTop

end MeetLaws
