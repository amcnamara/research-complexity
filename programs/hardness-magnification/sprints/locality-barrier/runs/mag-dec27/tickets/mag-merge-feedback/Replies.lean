import Std

/- Count all rows admitting a common reply on some isolating outside
   word.  The outside word may be different for each row. -/
namespace FeedbackReplies
variable {A Z R M U : Type}

theorem countByImage (xs : List A) (ys : List M) (f : A → M)
    (nd : xs.Nodup) (mem : ∀ a ∈ xs, f a ∈ ys)
    (inj : ∀ a ∈ xs, ∀ b ∈ xs, f a = f b → a = b) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x tail ih =>
    obtain ⟨fresh, nd'⟩ := List.nodup_cons.mp nd
    obtain ⟨l, r, hy⟩ := List.mem_iff_append.mp (mem x (by simp))
    subst ys
    have ht : ∀ a ∈ tail, f a ∈ l ++ r := by
      intro a ha
      have ne : f a ≠ f x := by
        intro eq
        have e := inj a (by simp [ha]) x (by simp) eq
        exact fresh (e ▸ ha)
      have h := mem a (by simp [ha])
      simpa [ne] using h
    have hi : ∀ a ∈ tail, ∀ b ∈ tail, f a = f b → a = b := by
      intro a ha b hb
      exact inj a (by simp [ha]) b (by simp [hb])
    have h := ih (l ++ r) nd' ht hi
    simp only [List.length_cons, List.length_append] at h ⊢
    omega

theorem unionSize (keys : List U) (out : U → List M) (bound : Nat)
    (size : ∀ k ∈ keys, (out k).length ≤ bound) :
    (keys.flatMap out).length ≤ keys.length * bound := by
  induction keys with
  | nil => simp
  | cons head rest ih =>
    have h := size head (by simp)
    have t := ih (fun k hk => size k (by simp [hk]))
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul]
    omega

/-- A fixed schedule with the outside answers pinned to r gives the
    same decision when replaying any row with the same sent messages. -/
theorem oneReply (yes : A → Z → Prop) (reply : A → Z → R) (send : A → R → M)
    (r : R) (rows : List A) (nd : rows.Nodup)
    (replay : ∀ a b z, reply a z = r → send a r = send b r → yes a z → yes b z)
    (isolated : ∀ a ∈ rows, ∃ z, reply a z = r ∧ yes a z ∧ ∀ b, yes b z → b = a)
    (keys : List U) (out : U → List M) (bound : Nat)
    (cover : ∀ a ∈ rows, ∃ k ∈ keys, send a r ∈ out k)
    (size : ∀ k ∈ keys, (out k).length ≤ bound) :
    rows.length ≤ keys.length * bound := by
  apply Nat.le_trans _ (unionSize keys out bound size)
  apply countByImage rows (keys.flatMap out) (fun a => send a r) nd
  · intro a ha
    exact List.mem_flatMap.mpr (cover a ha)
  · intro a ha b _ eq
    obtain ⟨z, hr, hy, unique⟩ := isolated a ha
    exact (unique b (replay a b z hr eq hy)).symm

#print axioms countByImage
#print axioms unionSize
#print axioms oneReply
end FeedbackReplies
