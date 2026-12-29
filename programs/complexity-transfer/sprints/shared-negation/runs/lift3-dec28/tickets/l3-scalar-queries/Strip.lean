import Mathlib.Data.Nat.Basic

namespace ScalarQueries

/-- Extra raw entries to the right of the ordinary rank window. -/
def kept (r w k j : ℕ) : Prop := r < j+w ∧ j ≤ r+w+k

/-- Every next tape coordinate comes from the old tape. No incoming
    permission is used to choose the times of the large reads. -/
theorem takeStep {r w k e j : ℕ} (unit : e ≤ 1)
    (want : kept (r+e) w k j) : kept r w (k+1) j := by
  unfold kept at *
  omega

theorem throughEpoch {r r' w k m j : ℕ} (step : r ≤ r') (count : r' ≤ r+m)
    (want : kept r' w k j) : kept r w (k+m) j := by
  unfold kept at *
  omega

theorem fill {r w k j : ℕ} (want : kept r w k j) :
    kept r w 0 j ∨ (r+w < j ∧ j ≤ r+w+k) := by
  unfold kept at *
  omega

/-- If two groups are read starting at the aligned position a, an
    offset of less than s is harmless for the next s positions. -/
theorem groups {a s off j : ℕ} (phase : off < s)
    (later : a+off < j) (last : j ≤ a+off+s) :
    (a < j ∧ j ≤ a+s) ∨ (a+s < j ∧ j ≤ a+2*s) := by omega

/- At any true state, every aligned response can be used. At another
    live state any asserted flag suffices to identify the target scalar.
    There is no need for the given member to occur in the subtable. -/
variable {X L V : Type*} {F : X → Prop} {key : X → L} {value : X → V}
  {sub : L → V → Prop} {x : X}

def ideal (S : X → Prop) (h : X → L) (c : X → V) (l : L) (v : V) :=
  ∃ y, S y ∧ h y = l ∧ c y = v

theorem safeAt {v : V} (member : F x)
    (injective : ∀ a b, F a → F b → key a = key b → a = b)
    (upper : ∀ l z, sub l z → ideal F key value l z)
    (reply : sub (key x) v) : value x = v := by
  obtain ⟨y, hy, he, hv⟩ := upper _ _ reply
  exact (congrArg value (injective y x hy member he)).symm.trans hv

theorem liveAt (member : F x)
    (lower : ∀ l z, ideal F key value l z → sub l z) :
    sub (key x) (value x) :=
  lower _ _ ⟨x, member, rfl, rfl⟩

#print axioms takeStep
#print axioms throughEpoch
#print axioms fill
#print axioms groups
#print axioms safeAt
#print axioms liveAt
end ScalarQueries
