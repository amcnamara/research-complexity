import Std

/- Correctness of the fixed digit gates on a feasible assignment of
   changed names. A word can be encoded injectively on live projections
   even when some other word produces the same digit list. -/
namespace SparseRouting
variable {I R D S : Type}
abbrev Table (I R : Type) := I → R → Bool
variable (Y : Table I R → Prop)
variable (encode : I → (R → Bool) → D → Bool) (assigned : S → Option I)

def Live (i : I) (w : R → Bool) := ∃ y, Y y ∧ y i = w

def digit (x : Table I R) (slot : S) (bit : D) : Bool :=
  match assigned slot with
  | none => false
  | some i => encode i (x i) bit

/-- For fixed list data, each output bit can be evaluated from just
    the prescribed chunk in each word of its bucket. -/
theorem fixedPins (chunk : I → D → R → Prop) (bucket : S → I → Prop)
    (localBit : ∀ i b w v, (∀ p, chunk i b p → w p = v p) →
      encode i w b = encode i v b)
    (route : ∀ a i, assigned a = some i → bucket a i)
    (x y : Table I R) (a : S) (b : D)
    (same : ∀ i p, bucket a i → chunk i b p → x i p = y i p) :
    digit encode assigned x a b = digit encode assigned y a b := by
  cases h : assigned a with
  | none => simp [digit, h]
  | some i =>
    simp only [digit, h]
    exact localBit i b _ _ (fun p hp => same i p (route a i h) hp)

/-- Feasibility is relative to the named coordinates of a node. -/
def fits (region : I → Prop) (x : Table I R) :=
  ∃ y, Y y ∧ ∀ i, region i → x i = y i

theorem failurePropagates (child parent : I → Prop) (x : Table I R)
    (sub : ∀ i, child i → parent i) (failed : ¬fits Y child x) :
    ¬fits Y parent x := by
  rintro ⟨y, hy, agree⟩
  exact failed ⟨y, hy, fun i hi => agree i (sub i hi)⟩

/-- After the list and reference tests, match the selected digits
    and require the reference everywhere else. The guard tests all
    actual words for membership in their own projection. -/
def check (ref x : Table I R) :=
  (∀ i, Live Y i (x i)) ∧ ∃ y, Y y ∧
    (∀ a b, digit encode assigned x a b = digit encode assigned y a b) ∧
    (∀ i, (¬∃ a, assigned a = some i) → y i = ref i)

theorem correct (ref x : Table I R)
    (cover : ∀ i, x i ≠ ref i → ∃ a, assigned a = some i)
    (uniqueOnLive : ∀ i w v, Live Y i w → Live Y i v →
      encode i w = encode i v → w = v) :
    check Y encode assigned ref x ↔ Y x := by
  constructor
  · rintro ⟨guard, y, hy, eq, outside⟩
    suffices x = y by rw [this]; exact hy
    funext i
    by_cases present : ∃ a, assigned a = some i
    · obtain ⟨a, ha⟩ := present
      apply uniqueOnLive i _ _ (guard i) ⟨y, hy, rfl⟩
      funext b
      simpa only [digit, ha] using eq a b
    · rw [outside i present]
      exact Classical.byContradiction (fun diff => present (cover i diff))
  · intro hx
    refine ⟨fun i => ⟨x, hx, rfl⟩, x, hx, fun _ _ => rfl, ?_⟩
    intro i missing
    exact Classical.byContradiction (fun diff => missing (cover i diff))

#print axioms fixedPins
#print axioms failurePropagates
#print axioms correct
end SparseRouting
