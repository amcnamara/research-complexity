import Rows

/-! Instantiate the pinned two-table results for a whole sequence of names.
A ballot for one destination bit reads one complete row at one old label.
No agreement is assumed between the good voters for different old lists. -/
namespace MiddleCheck
open JoinedWeights

variable {I F W L N : Type*} [AddCommGroup F] [AddCommGroup W] [AddCommGroup L]

def total (rhs : N → W) (first : N) : List N → W
  | [] => rhs first
  | a :: t => total rhs first t + rhs a

def foldRows (tab : N → Rows I F L) (first : N) : List N → Rows I F L
  | [] => tab first
  | a :: t => addRows (foldRows tab first t) (tab a)

variable {U : AddSubgroup (I → F)} {A : (I → F) →+ W} {H : (I → F) →+ L}
  {rhs : N → W} {tab : N → Rows I F L}

theorem foldUpper (entry : ∀ a, below (tab a) (ideal U A H (rhs a)))
    (first : N) (t : List N) :
    below (foldRows tab first t) (ideal U A H (total rhs first t)) := by
  induction t with
  | nil => exact entry first
  | cons a _ ih => exact addUpper ih (entry a)

theorem foldLower (entry : ∀ a, below (ideal U A H (rhs a)) (tab a))
    (supply : ∀ a, ∃ x ∈ U, A x = rhs a) (first : N) (t : List N) :
    below (ideal U A H (total rhs first t)) (foldRows tab first t) := by
  induction t with
  | nil => exact entry first
  | cons a _ ih => exact addLower ih (entry a) (supply a)

variable {K J B : Type*}
  (lists : K → (I → F) →+ W) (labels : J → (I → F) →+ L)
  (tables : K → J → N → Rows I F L)
  (first : N) (more : B → List N)
  (send : B → (I → F → Prop) → Prop)

def ballot (k : K) (j : J) : Prop :=
  ∃ b h, complete (foldRows (tables k j) first (more b) h) ∧
    send b (foldRows (tables k j) first (more b) h)

-- k is an old auxiliary list, j an old labelling and b a choice of
-- the new coordinate and new auxiliary values. Fix one output bit.
variable (pool : Finset J) (bit : Prop)

theorem protect [Nonempty I]
    (majority : ∀ k, wins pool (fun j => good U (lists k) (labels j)))
    (upper : ∀ k j a, below (tables k j a) (ideal U (lists k) (labels j) (rhs a)))
    (sound : ∀ k b x, x ∈ U → lists k x = total rhs first (more b) →
      send b (fun i v => x i = v) → bit) :
    (∃ k, wins pool (ballot tables first more send k)) → bit := by
  rintro ⟨k, result⟩
  refine voteUpper pool _ _ (majority k) bit ?_ result
  rintro j ok ⟨b, h, all, sent⟩
  obtain ⟨x, hx, eq, _, row⟩ :=
    readRow ok (foldUpper (upper k j) first (more b)) h all
  apply sound k b x hx eq
  have e : foldRows (tables k j) first (more b) h = (fun i v => x i = v) := by
    funext i v
    exact propext (row i v)
  rwa [e] at sent

-- At exact weight even a colliding label preserves every true contribution
-- by positivity. Lower correctness on a single old list suffices.
theorem deliver (many : 0 < pool.card) (k : K)
    (supply : ∀ a, ∃ x ∈ U, lists k x = rhs a)
    (lower : ∀ j a, below (ideal U (lists k) (labels j) (rhs a)) (tables k j a))
    (positive : ∀ b p q, (∀ i v, p i v → q i v) → send b p → send b q)
    (liftBit : bit → ∃ b x, x ∈ U ∧ lists k x = total rhs first (more b) ∧
      send b (fun i v => x i = v)) :
    bit → ∃ k', wins pool (ballot tables first more send k') := by
  intro needed
  obtain ⟨b, x, hx, eq, sent⟩ := liftBit needed
  refine ⟨k, pool, Finset.Subset.refl _, by omega, ?_⟩
  intro j _
  have flags : ∀ i, foldRows (tables k j) first (more b) (labels j x) i (x i) :=
    fun i => foldLower (lower j) supply first (more b) _ i _ ⟨x, hx, eq, rfl, rfl⟩
  refine ⟨b, labels j x, fun i => ⟨_, flags i⟩, positive b _ _ ?_ sent⟩
  rintro i v rfl
  exact flags i

#print axioms foldUpper
#print axioms foldLower
#print axioms protect
#print axioms deliver
end MiddleCheck
