import Std

/- The coordinate exceptions after leaving one or two selectors free.
   An observation can disappear, or the observation containing the
   fixed read and the child's output can be the same after substitution. -/
namespace Packed
variable {I O : Type}

def Small1 (e : I → Prop) := ∀ u v, e u → e v → u = v
def Small2 (e : I → Prop) :=
  ∀ u v w, e u → e v → e w → u = v ∨ u = w ∨ v = w

def clean (paid extra : I → Prop) := ∀ c, paid c → ¬extra c

variable {paid extra : I → Prop} {u v : I}

theorem single (n : Small1 extra)
    (outside : ¬paid u) (observed : extra u) : clean paid extra := by
  intro c within also
  exact outside ((n c u also observed) ▸ within)

theorem pair (n : Small2 extra)
    (ou : ¬paid u) (ov : ¬paid v) (a : extra u) (b : extra v) (diff : u ≠ v) :
    clean paid extra := by
  intro c within also
  rcases n u v c a b also with h | h | h
  · exact diff h
  · exact ou (h.symm ▸ within)
  · exact ov (h.symm ▸ within)

/-- Six occurrences are listed with their unobserved coordinates first,
    followed by the two occurrences inside the row and the other two.
    A none entry is an erased occurrence. -/
def smallSupport (xs : List (Option O)) (limit : Nat) :=
  ∃ ys : List (Option O), ys.length ≤ limit ∧
    ∀ y : O, (some y) ∈ xs → (some y) ∈ ys

theorem oneWord (n : Small1 extra) (ou : ¬paid u)
    (f : I → Option O) (x y : Option O)
    (drop : ¬extra u → f u = none)
    (join : clean paid extra → x = y) :
    smallSupport [f u, x, y] 2 := by
  by_cases h : extra u
  · rw [join (single n ou h)]
    exact ⟨[f u, y], by simp, by simp⟩
  · rw [drop h]
    exact ⟨[x, y], by simp, by simp⟩

theorem twoWords (n : Small2 extra) (ou : ¬paid u) (ov : ¬paid v)
    (f : I → Option O) (x y z w : Option O)
    (dropU : ¬extra u → f u = none)
    (dropV : ¬extra v → f v = none)
    (join : clean paid extra → x = y) :
    smallSupport [f u, f v, x, y, z, w] 5 := by
  by_cases a : extra u
  · by_cases b : extra v
    · by_cases e : u = v
      · rw [e]
        exact ⟨[f v, x, y, z, w], by simp, by simp [or_assoc]⟩
      · rw [join (pair n ou ov a b e)]
        exact ⟨[f u, f v, y, z, w], by simp, by simp [or_assoc]⟩
    · rw [dropV b]
      exact ⟨[f u, x, y, z, w], by simp, by simp⟩
  · rw [dropU a]
    exact ⟨[f v, x, y, z, w], by simp, by simp⟩

#print axioms single
#print axioms pair
#print axioms oneWord
#print axioms twoWords
end Packed
