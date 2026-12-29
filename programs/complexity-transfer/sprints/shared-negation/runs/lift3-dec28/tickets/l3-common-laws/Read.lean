import Mathlib.Data.Finset.Card

namespace CommonLaws

variable {V I K : Type*} {F : Set V} {key : V → K} {read : V → I → Bool}

/-- At a certified query the sender need only return one value at the requested key. -/
theorem requested
    (inj : Set.InjOn key F) {actual : V} (valid : actual ∈ F)
    {i : I} {b : Bool}
    (projected : ∃ y ∈ F, key y = key actual ∧ read y i = b) :
    read actual i = b := by
  obtain ⟨y,hy,hk,hb⟩ := projected
  rw [inj hy valid hk] at hb
  exact hb

/-- All samples, even with sample-dependent partial tables, must miss one fixed
    set of positions of large size. Nonexistence at the key allows no acceptance. -/
theorem terminal (inj : Set.InjOn key F) (k : K)
    (target : I → Bool) (pool : Finset I) (dist : ℕ) (len : dist ≤ pool.card)
    (apart : ∀ y ∈ F, key y = k → ∃ bad : Finset I, bad ⊆ pool ∧
      dist ≤ bad.card ∧ ∀ i ∈ bad, read y i ≠ target i)
    (passes : Finset I → Prop)
    (presence : ∀ S, passes S → ∃ y ∈ F, key y = k)
    (upper : ∀ S, passes S → ∀ i ∈ S, ∃ y ∈ F, key y = k ∧ read y i = target i) :
    ∃ bad : Finset I, bad ⊆ pool ∧ dist ≤ bad.card ∧
      ∀ S, passes S → ∀ i ∈ S, i ∉ bad := by
  by_cases h : ∃ y ∈ F, key y = k
  · obtain ⟨y,hy,hk⟩ := h
    obtain ⟨bad,sub,size,ne⟩ := apart y hy hk
    refine ⟨bad,sub,size,?_⟩
    intro S yes i hi ib
    apply ne i ib
    apply requested (read := read) inj hy
    rw [hk]
    exact upper S yes i hi
  · exact ⟨pool, fun _ hx => hx, len, fun S hs => (h (presence S hs)).elim⟩

/-- A constant refresh period works even when the state pools histories that
    increased the rank different numbers of times. -/
theorem carry {r r' l width : ℕ} (step : r' ≤ r+1) (active : 0 < l) :
    r' + width + (l-1) ≤ r + width + l := by omega

theorem align {r width s off j : ℕ} (pos : 0 < s) (defn : off = (r+width)%s)
    (hj : j < s) : off+j < 2*s ∧ (r+width)/s*s+(off+j) = r+width+j := by
  have m := Nat.mod_lt (r+width) pos
  have d := Nat.mod_add_div (r+width) s
  rw [Nat.mul_comm s] at d
  omega

#print axioms requested
#print axioms terminal
#print axioms carry
#print axioms align
end CommonLaws
