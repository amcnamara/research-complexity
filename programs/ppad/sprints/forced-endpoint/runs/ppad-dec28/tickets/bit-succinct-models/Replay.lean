import Std

/- One arbitrary row, one arbitrary model. Inputs and constants are fixed in the
   gate operations. A rule may read several earlier gates, with any fan-out. -/
namespace DirectedReplay

abbrev State (n : Nat) := Fin n → Bool

variable {n : Nat}
def Forward (rule : Fin n → State n → Bool) : Prop :=
  ∀ i u v, (∀ j : Fin n, j.val < i.val → u j = v j) → rule i u = rule i v

def Consistent (rule : Fin n → State n → Bool) (u : State n) :=
  ∀ i, u i = rule i u

theorem unique {rule : Fin n → State n → Bool} (hf : Forward rule)
    {u v : State n} (hu : Consistent rule u) (hv : Consistent rule v) : u = v := by
  have h : ∀ k : Nat, ∀ i : Fin n, i.val < k → u i = v i := by
    intro k
    induction k with
    | zero => intro i hi; omega
    | succ k ih =>
      intro i hi
      exact (hu i).trans ((hf i u v (fun j hj => ih j (by omega))).trans (hv i).symm)
  exact funext fun i => h n i i.isLt

theorem local_iff {rule : Fin n → State n → Bool} (hf : Forward rule)
    {u : State n} (hu : Consistent rule u) (v : State n) :
    (∃ i, v i ≠ rule i v) ↔ v ≠ u := by
  constructor
  · rintro ⟨i, hi⟩ h
    subst v
    exact hi (hu i)
  · intro hn
    apply Classical.byContradiction
    intro he
    exact hn (unique hf (fun i => Classical.byContradiction (fun h => he ⟨i, h⟩)) hu)

def lock (r x : Bool) := x || (r && !r)

theorem lock_exact (r x : Bool) : lock r x = x := by
  cases r <;> cases x <;> rfl

noncomputable def root (out : State n → Bool) (actual copy : State n) : Bool := by
  classical
  exact if actual = copy then out copy else !(out copy)

theorem crossing (h : Nat → Bool) (b : Bool) {j t : Nat}
    (hle : j ≤ t) (hj : h j = b) (ht : h t ≠ b) :
    ∃ i, i < t ∧ h i = b ∧ h (i+1) = !b := by
  induction t with
  | zero =>
    have : j = 0 := by omega
    exact False.elim (ht (this ▸ hj))
  | succ t ih =>
    by_cases hlast : h t = b
    · refine ⟨t, Nat.lt_succ_self _, hlast, ?_⟩
      cases b <;> cases he : h (t+1) <;> simp_all
    · have : j ≠ t+1 := by intro hje; exact ht (hje ▸ hj)
      obtain ⟨i, hi, hx⟩ := ih (by omega) hlast
      exact ⟨i, by omega, hx⟩

/-- At the first cut the original is exact. At the second all original
    gates are frozen. The lock keeps both replays consistent at these cuts.
    No assumptions about intermediate or later values of the root. -/
theorem directed {rule : Fin n → State n → Bool} (hf : Forward rule)
    {u : State n} (hu : Consistent rule u) (v a z : State n)
    (ha : Consistent rule a) (hz : Consistent rule z)
    (out : State n → Bool) (b : Bool)
    (cover : out u ≠ b → ∃ i, v i ≠ rule i v)
    (h : Nat → Bool) {cut t : Nat} (hct : cut ≤ t)
    (h0 : h 0 = root out u a) (hc : h cut = root out v z)
    (ht : h t ≠ b) :
    ∃ i, i < t ∧ h i = b ∧ h (i+1) = !b := by
  have ea := unique hf ha hu
  have ez := unique hf hz hu
  subst a
  subst z
  by_cases he : out u = b
  · exact crossing h b (Nat.zero_le t) (by simpa [root, he] using h0) ht
  · have hn := (local_iff hf hu v).mp (cover he)
    have hneg : (!(out u)) = b := by
      cases b <;> cases ho : out u <;> simp_all
    exact crossing h b hct ((show h cut = (!(out u)) by simpa [root, hn] using hc).trans hneg) ht

#print axioms unique
#print axioms local_iff
#print axioms lock_exact
#print axioms directed
end DirectedReplay
