import Std

/-!
Counting the bad original seeds. For a chosen description d, the bits kept
outside its private coordinates determine the side information. A pattern
from a small list then determines all missing bits. The description may
depend on the entire seed. No bound on the size of the side alphabet enters.
-/
namespace SharedFibers

private theorem indexReads {α : Type} [DecidableEq α] {a : α} {l : List α}
    (h : a ∈ l) : l[l.idxOf a]? = some a := by
  induction l with
  | nil => simp at h
  | cons b l ih =>
    by_cases eq : b = a
    · subst b
      simp
    · have tail : a ∈ l := (List.mem_cons.mp h).resolve_left (Ne.symm eq)
      have no : (b == a) = false := by simp [eq]
      simp [List.idxOf_cons, no, ih tail]

private theorem packLt {i j m n : Nat} (a : i < m) (b : j < n) :
    i * n + j < m * n := by
  have h := Nat.mul_le_mul_right n a
  rw [Nat.succ_mul] at h
  omega

private theorem unpack {i j k l n : Nat} (small : j < n) (other : l < n)
    (e : i * n + j = k * n + l) : i = k ∧ j = l := by
  have upper (a : i < k) := packLt a small
  have lower (a : k < i) := packLt a other
  have a : i = k := by
    by_cases h : i < k
    · have := upper h
      omega
    by_cases h' : k < i
    · have := lower h'
      omega
    omega
  subst k
  exact ⟨rfl, Nat.add_left_cancel e⟩

private theorem countCodes {α : Type} (f : α → Nat) (xs : List α)
    (distinct : xs.Nodup) (codes : List Nat)
    (contained : ∀ a ∈ xs, f a ∈ codes)
    (injective : ∀ a ∈ xs, ∀ b ∈ xs, f a = f b → a = b) :
    xs.length ≤ codes.length := by
  induction xs generalizing codes with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp distinct
    have hit := contained x List.mem_cons_self
    have remaining := ih rest (codes.erase (f x)) (by
      intro a ha
      have ha' := List.mem_cons_of_mem x ha
      have ne : f a ≠ f x := by
        intro eq
        have same := injective a ha' x List.mem_cons_self eq
        exact fresh (same ▸ ha)
      exact (List.mem_erase_of_ne ne).mpr (contained a ha')) (by
        intro a ha b hb
        exact injective a (List.mem_cons_of_mem x ha) b (List.mem_cons_of_mem x hb))
    rw [List.length_erase_of_mem hit] at remaining
    rw [List.length_cons]
    have := List.length_pos_of_mem hit
    omega

/-- Choose one offending descriptor per bad seed. Only its own fiber must
be small. The lists for other descriptors or side values may be arbitrary. -/
theorem adaptiveBound {Seed Side Pattern : Type} [DecidableEq Pattern]
    (bad : List Seed) (nd : bad.Nodup)
    (D R K : Nat) (desc : Seed → Nat) (rest : Nat → Seed → Nat)
    (side : Nat → Seed → Side) (pattern : Nat → Seed → Pattern)
    (variants : Nat → Side → List Pattern)
    (hdesc : ∀ u ∈ bad, desc u < D)
    (hrest : ∀ u ∈ bad, rest (desc u) u < R)
    (known : ∀ d u v, rest d u = rest d v → side d u = side d v)
    (recover : ∀ d u v, rest d u = rest d v → pattern d u = pattern d v → u = v)
    (member : ∀ u ∈ bad, pattern (desc u) u ∈ variants (desc u) (side (desc u) u))
    (small : ∀ u ∈ bad, (variants (desc u) (side (desc u) u)).length ≤ K) :
    bad.length ≤ D * (R * K) := by
  let ix := fun d u => (variants d (side d u)).idxOf (pattern d u)
  let inner := fun d u => rest d u * K + ix d u
  let encode := fun u => desc u * (R * K) + inner (desc u) u
  have hi (u) (h : u ∈ bad) : ix (desc u) u < K :=
    Nat.lt_of_lt_of_le (List.idxOf_lt_length (member u h)) (small u h)
  have hj (u) (h : u ∈ bad) : inner (desc u) u < R * K :=
    packLt (hrest u h) (hi u h)
  have hcodes : ∀ u ∈ bad, encode u ∈ List.range (D * (R * K)) := by
    intro u h
    exact List.mem_range.mpr (packLt (hdesc u h) (hj u h))
  have hinj : ∀ u ∈ bad, ∀ v ∈ bad, encode u = encode v → u = v := by
    intro u hu v hv e
    obtain ⟨hd, h⟩ := unpack (hj u hu) (hj v hv) e
    obtain ⟨hr, hx⟩ := unpack (hi u hu) (hi v hv) h
    rw [← hd] at hr hx
    have hs := known _ _ _ hr
    apply recover _ _ _ hr
    have a := indexReads (member u hu)
    have b := indexReads (member v hv)
    rw [← hd] at b
    change (variants _ _)[ix (desc u) u]? = _ at a
    change (variants _ _)[ix (desc u) v]? = _ at b
    rw [hx, hs] at a
    exact Option.some.inj (a.symm.trans b)
  simpa using countCodes encode bad nd _ hcodes hinj

#print axioms adaptiveBound

end SharedFibers
