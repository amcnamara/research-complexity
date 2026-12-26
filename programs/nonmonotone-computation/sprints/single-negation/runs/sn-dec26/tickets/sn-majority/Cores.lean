import Std

/- Finite interpolation, equation (3). Each endpoint has equal mass.
   The input list already includes only the retained lower ones of this port. -/
namespace SparsePort

abbrev Word (ι : Type) := ι → Bool
variable {ι : Type}

def term (s : List ι) (x : Word ι) := s.all x
def avoids (t : List ι) (x : Word ι) := t.all (fun i => !x i)
def dnf (cs : List (List ι)) (x : Word ι) := cs.any (fun s => term s x)
def disjoint (s t : List ι) := ∀ i, i ∈ t → i ∉ s

/-- For a population cutoff U, any subfamily with sufficient mass after
    j density increments has width below w and still contains V witnesses.
    In the application this follows by sampling each block without replacement. -/
def Bound (l : List (Word ι)) (U V k w : Nat) : Prop :=
  ∀ s : List ι, s.Nodup → ∀ c, c ≤ (l.filter (term s)).length →
    U ≤ (4*k)^s.length * c → s.length < w ∧ V ≤ c

theorem core (l : List (Word ι)) {U V k w : Nat} (bd : Bound l U V k w)
    (s : List ι) (nd : s.Nodup)
    (big : U ≤ (4*k)^s.length * (l.filter (term s)).length)
    (fuel : Nat) (enough : w ≤ s.length + fuel) :
    ∃ a : List ι, a.length < w ∧ V ≤ (l.filter (term a)).length ∧
      ∀ i, i ∉ a →
        4*k * ((l.filter (term a)).filter (fun x => x i)).length ≤
          (l.filter (term a)).length := by
  induction fuel generalizing s with
  | zero =>
    have := (bd s nd _ (Nat.le_refl _) big).1
    omega
  | succ f ih =>
    obtain ⟨short,mass⟩ := bd s nd _ (Nat.le_refl _) big
    by_cases stop : ∀ i, i ∉ s →
        4*k * ((l.filter (term s)).filter (fun x => x i)).length ≤
          (l.filter (term s)).length
    · exact ⟨s,short,mass,stop⟩
    have next : ∃ i, i ∉ s ∧ (l.filter (term s)).length <
        4*k * ((l.filter (term s)).filter (fun x => x i)).length := by
      apply Classical.byContradiction
      intro no
      exact stop fun i hi => Nat.le_of_not_gt fun h => no ⟨i,hi,h⟩
    obtain ⟨i,hi,rise⟩ := next
    apply ih (i::s) (List.nodup_cons.mpr ⟨hi,nd⟩)
    · have eq : l.filter (term (i::s)) =
          (l.filter (term s)).filter (fun x => x i) := by
        rw [List.filter_filter]
        apply List.filter_congr
        intro x _
        simp [term]
      rw [eq, List.length_cons, Nat.pow_succ, Nat.mul_assoc]
      exact Nat.le_trans big (Nat.mul_le_mul_left _ (Nat.le_of_lt rise))
    · simp only [List.length_cons]
      omega

private theorem cut (l : List (Word ι)) (i : ι) (t : List ι) :
    (l.filter (avoids t)).length ≤
      (l.filter (avoids (i::t))).length + (l.filter (fun x => x i)).length := by
  induction l with
  | nil => simp
  | cons x l ih =>
    have e : avoids (i::t) x = (!x i && avoids t x) := by simp [avoids]
    cases a : x i <;> cases b : avoids t x <;>
      simp [List.filter_cons,e,a,b] <;> omega

private theorem holesBound (l : List (Word ι)) (t : List ι) (k : Nat)
    (small : ∀ i, i ∈ t → 4*k * (l.filter (fun x => x i)).length ≤ l.length) :
    4*k*l.length ≤ 4*k*(l.filter (avoids t)).length + t.length*l.length := by
  induction t with
  | nil =>
    have clear : l.filter (avoids []) = l := List.filter_eq_self.mpr (by simp [avoids])
    simp [clear]
  | cons i t ih =>
    have e := Nat.mul_le_mul_left (4*k) (cut l i t)
    rw [Nat.mul_add] at e
    have a := ih fun j hj => small j (List.mem_cons_of_mem _ hj)
    have b := small i (by simp)
    rw [List.length_cons,Nat.succ_mul t.length l.length]
    omega

theorem survives (l : List (Word ι)) (t : List ι) {k : Nat} (pos : 0 < k)
    (len : t.length ≤ k)
    (small : ∀ i, i ∈ t → 4*k * (l.filter (fun x => x i)).length ≤ l.length) :
    3*l.length ≤ 4*(l.filter (avoids t)).length := by
  have e := holesBound l t k small
  rw [Nat.mul_assoc,Nat.mul_assoc] at e
  have b := Nat.mul_le_mul_right l.length len
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [Nat.mul_left_comm k 3, Nat.mul_left_comm k 4]
  omega

/-- Build a narrow DNF at a prescribed discard budget. Witnesses for each
    upper port value come from the current list, before later discards. -/
theorem interpolate (l : List (Word ι)) {U V k w : Nat}
    (bd : Bound l U V k w) (hu : 0 < U) (hv : 0 < V) (hk : 0 < k) :
    ∃ cs : List (List ι), (∀ s, s ∈ cs → s.length < w) ∧
      (l.filter (fun x => !dnf cs x)).length < U ∧
      ∀ t : List ι, t.length ≤ k → (∃ s, s ∈ cs ∧ disjoint s t) →
        3*V ≤ 4*(l.filter (avoids t)).length := by
  suffices aux : ∀ n (xs : List (Word ι)), xs.length ≤ n → Bound xs U V k w →
      ∃ cs : List (List ι), (∀ s, s ∈ cs → s.length < w) ∧
        (xs.filter (fun x => !dnf cs x)).length < U ∧
        ∀ t : List ι, t.length ≤ k → (∃ s, s ∈ cs ∧ disjoint s t) →
          3*V ≤ 4*(xs.filter (avoids t)).length from aux l.length l (Nat.le_refl _) bd
  have empty (xs : List (Word ι)) : xs.filter (fun x => !dnf [] x) = xs :=
    List.filter_eq_self.mpr (by simp [dnf])
  intro n
  induction n with
  | zero =>
    intro xs len _
    refine ⟨[],by simp,?_,by simp⟩
    rw [empty]
    omega
  | succ n ih =>
    intro xs len bound
    by_cases done : xs.length < U
    · exact ⟨[], by simp, by rw [empty]; exact done, by simp⟩
    obtain ⟨s,width,mass,small⟩ := core xs bound [] (by simp)
      (by rw [show xs.filter (term []) = xs from List.filter_eq_self.mpr (by simp [term])];
          simpa using Nat.le_of_not_gt done) w (by simp)
    let ys := xs.filter fun x => !term s x
    have sub : ys.Sublist xs := List.filter_sublist
    have short : ys.length ≤ n := by
      have sum := (List.filter_append_perm (term s) xs).length_eq
      rw [List.length_append] at sum
      unfold ys
      omega
    have bdy : Bound ys U V k w := by
      intro a nd c size big
      exact bound a nd c (Nat.le_trans size (sub.filter _).length_le) big
    obtain ⟨cs,widths,miss,wit⟩ := ih ys short bdy
    refine ⟨s::cs,?_,?_,?_⟩
    · intro a ha
      rcases List.mem_cons.mp ha with rfl | mem
      · exact width
      · exact widths a mem
    · unfold ys at miss
      rw [List.filter_filter] at miss
      simpa only [dnf,List.any_cons,Bool.not_or,Bool.and_comm] using miss
    · rintro t count ⟨a,mem,dis⟩
      rcases List.mem_cons.mp mem with rfl | mem
      · have e := survives (xs.filter (term a)) t hk count fun i hi => small i (dis i hi)
        have h := (List.Sublist.filter (avoids t)
          (show (xs.filter (term a)).Sublist xs from List.filter_sublist)).length_le
        omega
      · have e := wit t count ⟨a,mem,dis⟩
        exact Nat.le_trans e (Nat.mul_le_mul_left _ (sub.filter _).length_le)

#print axioms core
#print axioms survives
#print axioms interpolate
end SparsePort
